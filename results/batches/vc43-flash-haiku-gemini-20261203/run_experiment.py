"""Paired experiment runner. Uses the shared harness with isolated artifacts and checkpoints."""
import concurrent.futures as cf
from datetime import datetime, timezone
import hashlib, json, os, signal, subprocess, sys, threading, time, traceback, uuid
import re
from pathlib import Path

BATCH=Path(__file__).resolve().parent
ROOT=BATCH.parents[2]
sys.path.insert(0,str(ROOT))
for key in ('ANTHROPIC_API_KEY','ANTHROPIC_BASE_URL','ANTHROPIC_AUTH_TOKEN','BASETEN_API_KEY','BASETEN_BASE_URL','GOOGLE_API_KEY','GOOGLE_GEMINI_BASE_URL','GEMINI_API_KEY'):
    os.environ.pop(key,None)
os.environ['LAB_ROOT']=str(ROOT)
os.environ['ANTHROPIC_CUSTOM_HEADERS']='x-session-affinity: '+str(uuid.uuid4())
from lab_core import paths
paths.load_env()

def now(): return datetime.now(timezone.utc).isoformat()
def read(p): return json.loads(p.read_text())
def write(p,data):
    tmp=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp')
    tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    tmp.replace(p)

def retry_http_transport(call,*args,**kwargs):
    import httpx, httpx2
    for attempt in range(3):
        try:
            return call(*args,**kwargs)
        except (httpx.TransportError,httpx2.TransportError):
            if attempt==2: raise
            print(f'Retrying interrupted model stream ({attempt+1}/3)',flush=True)
            time.sleep(2**attempt)

def collect_completion(stream):
    # The final parser rejects ordinary length/content-filter completions.
    # The adapter needs the raw accumulated completion, as create() returns.
    stream.until_done()
    return stream.current_completion_snapshot

if '--agent' in sys.argv:
    import runpy, fcntl
    from lab_core.sandbox.sandbox import Sandbox
    original_start=Sandbox.start
    def serialized_start(self):
        with (BATCH/'sandbox-start.lock').open('w') as guard:
            fcntl.flock(guard,fcntl.LOCK_EX)
            return original_start(self)
    Sandbox.start=serialized_start
    from lab_core.harness.adapters.anthropic import AnthropicAdapter
    from lab_core.harness.adapters.baseten import BasetenAdapter
    for cls in (AnthropicAdapter,BasetenAdapter):
        original=cls.__init__
        def init(self,*args,_original=original,_streaming=(cls is BasetenAdapter),**kwargs):
            _original(self,*args,**kwargs)
            self.client=self.client.with_options(timeout=180,max_retries=2)
            if _streaming:
                import openai, httpx
                resource=self.client.chat.completions
                original_create=resource.create
                def streamed_create(*args,**kwargs):
                    # The SDK stream helper calls create(stream=True) internally.
                    if kwargs.get('stream'):
                        return original_create(*args,**kwargs)
                    for attempt in range(3):
                        try:
                            with resource.stream(*args,**kwargs,stream_options={'include_usage':True}) as stream:
                                response=collect_completion(stream)
                            print('DeepSeek response metadata: '+json.dumps({
                                'model':response.model,
                                'finish_reasons':[choice.finish_reason for choice in response.choices],
                                'usage':response.usage.model_dump(mode='json') if response.usage else None,
                                'tool_argument_chars':[[len(tc.function.arguments or '') for tc in (choice.message.tool_calls or [])] for choice in response.choices],
                            }),flush=True)
                            return response
                        except (openai.APIConnectionError,httpx.TransportError):
                            if attempt==2: raise
                            time.sleep(2**attempt)
                resource.create=streamed_create
                print('DeepSeek transport: streamed Chat Completions with SDK accumulation and usage',flush=True)
            else:
                original_chat=self.chat
                self.chat=lambda *a,**kw: retry_http_transport(original_chat,*a,**kw)
        cls.__init__=init
    sys.argv=['lab_core.harness.run',*sys.argv[sys.argv.index('--agent')+1:]]
    runpy.run_module('lab_core.harness.run',run_name='__main__')
    sys.exit(0)

from google import genai
from google.genai import types
from lab_core.evaluation import scoring
from lab_core.evaluation.judge import Judge, _VERDICT_SCHEMA
from lab_core.evaluation.run_eval import evaluate_run
from lab_core.evaluation.report import generate_report

manifest=read(BATCH/'manifest.json')
scoring._LLM_MATCH_MODEL=manifest['judge']
# Gemini uses the harness default 16,384 output-token cap.
slots=threading.BoundedSemaphore(manifest['judge_parallel_total'])
lock=threading.Lock()
rows=[{'index':t['index'],'task':t['task'],'model':model,'run_id':t['runs'][model],'status':'pending','n_criteria':t['n_criteria']} for t in manifest['tasks'] for model in manifest['models']]
started=now()

def update(row,**fields):
    with lock:
        row.update(fields)
        write(BATCH/'progress.json',{'started_at':started,'updated_at':now(),'rows':rows})
        print(f"[{row['index']:02} {row['model']}] {row['status']} {fields.get('error','')}",flush=True)

class CheckpointJudge(Judge):
    def __init__(self,row):
        super().__init__(manifest['judge'])
        self.client.close()
        self.client=genai.Client(http_options=types.HttpOptions(timeout=120000,
            retry_options=types.HttpRetryOptions(attempts=3,initial_delay=2,max_delay=20)))
        self.row=row
        self.cache=BATCH/'judge_checkpoints'/f"{row['index']:02}-{row['model']}"
        self.cache.mkdir(parents=True,exist_ok=True)
        self.local=threading.local()
        original_generate=self.client.models.generate_content
        def tracked_generate(*args,**kwargs):
            response=original_generate(*args,**kwargs)
            self.local.calls.append({'response_model':response.model_version,
                'usage':response.usage_metadata.model_dump(mode='json') if response.usage_metadata else {},
                'finish_reasons':[str(c.finish_reason) for c in (response.candidates or [])]})
            if any(str(c.finish_reason).endswith('MAX_TOKENS') for c in (response.candidates or [])):
                raise ValueError('Judge response truncated: MAX_TOKENS')
            return response
        self.client.models.generate_content=tracked_generate
    def evaluate(self,prompt_template,variables,temperature=0.0,_retries=2):
        payload={'model':self.model,'prompt':prompt_template.format(**variables),
                 'schema':_VERDICT_SCHEMA,'max_tokens':16384}
        digest=hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
        target=self.cache/(digest+'.json')
        if target.exists(): return read(target)['result']
        if halted.is_set(): raise RuntimeError('Gateway budget/auth blocker; successful checkpoints retained')
        begin=time.monotonic()
        self.local.calls=[]
        try:
            with slots:
                result=super().evaluate(prompt_template,variables,temperature,_retries)
        except Exception as error:
            check_blocker(str(error))
            raise
        if result.get('verdict') not in ('pass','fail') or not isinstance(result.get('reasoning'),str):
            raise ValueError('Invalid judge verdict or reasoning')
        write(target,{'result':result,'model':self.model,'criterion_title':variables.get('criterion_title'),
            'elapsed_seconds':time.monotonic()-begin,'completed_at':now(),'calls':self.local.calls})
        return result

# Keep optional file-name matching on the same requested judge, with the
# identical harness prompt and file previews. Exact/fuzzy matching stays intact.
def gemini_match(unresolved,available_files,output_dir):
    previews=[]
    for filename in available_files:
        try: content=scoring.read_file_as_text(output_dir/filename)[:500]
        except Exception: content='(could not read file)'
        previews.append(f'Filename: {filename}\nPreview: {content}\n')
    descriptions=[f'Deliverable key: {key}\nExpected filename: {value}' for key,value in unresolved.items()]
    prompt=('Match each unresolved deliverable to the most likely output file.\n\n'
            '## Unresolved Deliverables\n'+'\n'.join(descriptions)+'\n\n'
            '## Available Output Files\n'+'\n'.join(previews)+'\n\n'
            'For each deliverable, provide the matching filename from the available files, or null if no file matches.')
    schema={'type':'object','properties':{k:{'type':['string','null']} for k in unresolved},
            'required':list(unresolved),'additionalProperties':False}
    cache=BATCH/'matcher_checkpoints';cache.mkdir(exist_ok=True)
    target=cache/(hashlib.sha256(json.dumps({'model':manifest['judge'],'prompt':prompt,'schema':schema},sort_keys=True).encode()).hexdigest()+'.json')
    if target.exists():return read(target)['result']
    if halted.is_set():raise RuntimeError('Gateway blocked')
    with genai.Client(http_options=types.HttpOptions(timeout=120000,retry_options=types.HttpRetryOptions(attempts=3))) as client:
        with slots:
            response=client.models.generate_content(model=manifest['judge'],contents=prompt,
                config=types.GenerateContentConfig(max_output_tokens=16384,response_mime_type='application/json',response_json_schema=schema))
        result=json.loads(response.text)
    assert set(result)==set(unresolved)
    assert all(v is None or v in available_files for v in result.values())
    write(target,{'result':result,'response_model':response.model_version,'model':manifest['judge'],'completed_at':now()})
    return result
scoring._llm_match_deliverables=gemini_match

halted=threading.Event()
def is_gateway_blocker(message):
    text=message.lower()
    if 'in_flight_budget_exhausted' in text:
        return False
    markers=('spending limit','spending_limit','insufficient credit','insufficient balance',
             'credit balance is too low','budget exceeded','invalid api key','authenticationerror',
             'invalid_api_key','api key not valid','unauthenticated')
    payment_status=re.search(r'(?:error code:\s*|\bhttp\s+|\bstatus(?:_code)?[=: ]+)402\b|\b402\s+payment required\b',text)
    return any(marker in text for marker in markers) or bool(payment_status)

def check_blocker(message):
    if is_gateway_blocker(message):
        halted.set()
        write(BATCH/'blocker.json',{'at':now(),'error':message[-2000:]})

def agent(row):
    if halted.is_set():
        update(row,status='blocked',error='Gateway budget/auth blocker'); return False
    run_dir=ROOT/'results'/row['run_id']
    try:
        if (run_dir/'metrics.json').exists():
            config=read(run_dir/'config.json')
            assert config['model']==manifest['models'][row['model']] and config['task']==row['task'] and config['max_turns']==manifest['max_turns']
            update(row,status='agent_reused')
        else:
            if run_dir.exists():
                import shutil
                archive=BATCH/'interrupted_attempts'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
                archive.mkdir(parents=True)
                shutil.move(str(run_dir),str(archive/f"{row['index']:02}-{row['model']}"))
            update(row,status='agent_running',agent_started_at=now())
            log=BATCH/f"{row['index']:02}-{row['model']}-agent.log"
            cmd=[sys.executable,'-u',str(Path(__file__).resolve()),'--agent','--model',manifest['models'][row['model']],'--task',row['task'],'--run-id',row['run_id'],'--max-turns',str(manifest['max_turns'])]
            with log.open('w') as out:
                proc=subprocess.Popen(cmd,cwd=ROOT,stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
                try: rc=proc.wait(timeout=7200)
                except BaseException:
                    os.killpg(proc.pid,signal.SIGTERM)
                    try: proc.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        os.killpg(proc.pid,signal.SIGKILL); proc.wait()
                    raise
            if rc:
                check_blocker(log.read_text(errors='replace')[-12000:])
                raise RuntimeError(f'Agent exit {rc}; see {log.name}')
        metrics=read(run_dir/'metrics.json')
        update(row,status='agent_done',agent_completed_at=now(),turns=metrics['turn_count'],agent_seconds=metrics['wall_clock_seconds'],input_tokens=metrics['input_tokens'],output_tokens=metrics['output_tokens'],finished_cleanly=metrics['finished_cleanly'],finish_reason=metrics['finish_reason'])
        return True
    except Exception as e:
        update(row,status='agent_error',error=str(e),error_at=now()); return False

def grade(row):
    judge=None
    try:
        scores_path=ROOT/'results'/row['run_id']/'scores.json'
        scores=read(scores_path) if scores_path.exists() else None
        if scores:
            assert scores['judge_model']==manifest['judge'] and scores['task']==row['task']
        judge=CheckpointJudge(row)
        begin=time.monotonic()
        for attempt in range(3):
            if halted.is_set():raise RuntimeError('Gateway budget/auth blocker')
            if scores and not scores.get('n_grading_errors',0): break
            update(row,status='grading',grading_attempt=attempt+1)
            scores=evaluate_run(row['run_id'],row['task'],judge,parallel=manifest['judge_parallel_per_task'],retry_errors=bool(scores))
        generate_report(row['run_id'])
        update(row,status='completed' if not scores['n_grading_errors'] else 'grading_error',n_passed=scores['n_passed'],n_criteria=scores['n_criteria'],n_grading_errors=scores['n_grading_errors'],all_pass=scores['all_pass'],judge_seconds=round(time.monotonic()-begin,2),completed_at=now())
    except Exception as e:
        update(row,status='grading_error',error=f'{type(e).__name__}: {e}')
        traceback.print_exc()
    finally:
        if judge: judge.client.close()

def main():
    with cf.ThreadPoolExecutor(max_workers=manifest['agent_parallel']) as agents, cf.ThreadPoolExecutor(max_workers=manifest['judge_workers']) as judges:
        futures={agents.submit(agent,row):row for row in rows}
        grading=[]
        for future in cf.as_completed(futures):
            if future.result(): grading.append(judges.submit(grade,futures[future]))
        for future in cf.as_completed(grading): future.result()
    write(BATCH/'summary.json',{'started_at':started,'completed_at':now(),'rows':rows,'complete':all(r['status']=='completed' for r in rows)})
    print('EXPERIMENT FINISHED',flush=True)
    return 0 if all(r['status']=='completed' for r in rows) else 1

if __name__=='__main__':
    import fcntl
    with (BATCH/'runner.lock').open('w') as guard:
        fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
        sys.exit(main())
