import json
from pathlib import Path
from preflight import check
import openai
import os

client = openai.OpenAI(api_key=os.environ['BASETEN_API_KEY'],
    base_url=os.environ['BASETEN_BASE_URL'], timeout=180, max_retries=1)
with client.chat.completions.stream(model='deepseek-4.1-flash',
    messages=[{'role':'user','content':'Call finish with summary OK.'}],
    tools=[{'type':'function','function':{'name':'finish','description':'Finish',
        'parameters':{'type':'object','properties':{'summary':{'type':'string'}},'required':['summary']}}}],
    max_tokens=128000, temperature=0, stream_options={'include_usage':True}) as stream:
    result=stream.get_final_completion()
assert result.choices[0].message.tool_calls[0].function.name=='finish'
assert result.usage.prompt_tokens and result.usage.completion_tokens
data=result.model_dump(mode='json',exclude_none=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
client.close()
