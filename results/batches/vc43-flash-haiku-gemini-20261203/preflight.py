"""Probe the three explicitly requested models through the configured gateway."""
import concurrent.futures as cf
import json
import os
from pathlib import Path
import sys
import time
import uuid

BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[2]
sys.path.insert(0, str(ROOT))
from lab_core import paths
for key in ('ANTHROPIC_API_KEY', 'ANTHROPIC_BASE_URL', 'ANTHROPIC_AUTH_TOKEN',
            'BASETEN_API_KEY', 'BASETEN_BASE_URL', 'GOOGLE_API_KEY',
            'GOOGLE_GEMINI_BASE_URL', 'GEMINI_API_KEY'):
    os.environ.pop(key, None)
paths.load_env()
import anthropic
import openai
from google import genai
from google.genai import types
from lab_core.evaluation.judge import _VERDICT_SCHEMA

def check(model):
    start = time.monotonic()
    client = None
    try:
        if model.startswith('deepseek'):
            client = openai.OpenAI(api_key=os.environ['BASETEN_API_KEY'],
                                  base_url=os.environ['BASETEN_BASE_URL'], timeout=45, max_retries=0)
            result = client.chat.completions.create(model=model,
                messages=[{'role': 'user', 'content': 'Reply with only OK.'}], max_tokens=32)
            data = {'response_model': result.model, 'text': result.choices[0].message.content}
        elif model.startswith('claude'):
            client = anthropic.Anthropic(timeout=45, max_retries=0,
                default_headers={'x-session-affinity': str(uuid.uuid4())})
            result = client.messages.create(model=model,
                messages=[{'role': 'user', 'content': 'Reply with only OK.'}], max_tokens=32)
            data = {'response_model': result.model, 'text': str(result.content)}
        else:
            client = genai.Client(http_options=types.HttpOptions(timeout=45000,
                retry_options=types.HttpRetryOptions(attempts=1)))
            result = client.models.generate_content(model=model,
                contents='Return a pass verdict with reasoning: connection check succeeded.',
                config=types.GenerateContentConfig(max_output_tokens=16384,
                    response_mime_type='application/json', response_json_schema=_VERDICT_SCHEMA))
            parsed = json.loads(result.text)
            assert parsed['verdict'] == 'pass' and isinstance(parsed['reasoning'], str)
            data = {'response_model': result.model_version, 'text': result.text,
                    'usage': result.usage_metadata.model_dump(mode='json') if result.usage_metadata else None}
        return model, {'status': 'ok', 'seconds': round(time.monotonic()-start, 2), **data}
    except Exception as error:
        return model, {'status': 'error', 'type': type(error).__name__, 'detail': str(error)[:800],
                       'seconds': round(time.monotonic()-start, 2)}
    finally:
        if client:
            client.close()

if __name__ == '__main__':
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        result = dict(pool.map(check, ['deepseek-4.1-flash', 'claude-haiku-5-5', 'gemini-4-hydrogen']))
    (BATCH/'preflight.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    sys.exit(0 if all(x['status']=='ok' for x in result.values()) else 1)
