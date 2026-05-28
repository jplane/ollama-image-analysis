import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()


ollama_model = 'qwen3-vl:235b-instruct'

prompt = '''
Analyze this comic image and count the number of distinct panels
(individual framed scenes) shown. Return only the panel count.
'''

images = ['comic.jpeg']

format_schema = {
    'type': 'object',
    'properties': {
        'panel_count': {'type': 'integer'},
    },
    'required': ['panel_count'],
}

api_key = os.environ.get('ollama_api_key')


client = Client(
    host="https://ollama.com",
    headers={'Authorization': 'Bearer ' + api_key}
)

messages = [
  {
    'role': 'user',
    'content': prompt,
    'images': images,
  },
]

for part in client.chat(ollama_model, messages=messages, format=format_schema, stream=True):
  print(part['message']['content'], end='', flush=True)
