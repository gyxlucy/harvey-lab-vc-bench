"""Check raw multi-chunk tool arguments without executing a tool."""
from preflight import check
from pathlib import Path
import json
import os
import time
import openai

c=openai.OpenAI(api_key=os.environ['BASETEN_API_KEY'],base_url=os.environ['BASETEN_BASE_URL'],timeout=180,max_retries=0)
start=time.monotonic()
chunks=0
argument_chunks=[]
finish=[]
usage=None
delta_keys=set()
with c.chat.completions.create(model='deepseek-4.1-flash',temperature=0,max_tokens=8192,
    messages=[{'role':'user','content':'Call write with a Python program containing exactly 120 separate lines: print(1) through print(120). Use real newlines between the lines.'}],
    tools=[{'type':'function','function':{'name':'write','description':'Write code','parameters':{'type':'object','properties':{'code':{'type':'string'}},'required':['code']}}}],
    tool_choice={'type':'function','function':{'name':'write'}},stream=True,stream_options={'include_usage':True}) as stream:
    for chunk in stream:
        chunks+=1
        if chunk.usage:usage=chunk.usage.model_dump(mode='json')
        for choice in chunk.choices:
            if choice.finish_reason:finish.append(choice.finish_reason)
            delta_keys.update(choice.delta.model_dump(exclude_none=True))
            for tool in choice.delta.tool_calls or []:
                if tool.function and tool.function.arguments:argument_chunks.append(tool.function.arguments)
args=''.join(argument_chunks)
result={'chunks':chunks,'argument_chunks':len(argument_chunks),'argument_chars':len(args),
        'delta_keys':sorted(delta_keys),'finish_reasons':finish,'usage':usage,'seconds':time.monotonic()-start}
try:
    parsed=json.loads(args);result['json_valid']=True;result['lines']=len(parsed['code'].splitlines())
except Exception as e:result['json_valid']=False;result['parse_error']=str(e)
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
c.close()
