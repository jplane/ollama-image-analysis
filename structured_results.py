import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()


ollama_model = 'qwen3-vl:235b-instruct'

prompt = '''
Analyze this comic image and provide:
1. the number of distinct panels shown
2. the number of characters visible in the comic
3. 3 to 10 one-word thematic descriptions of the scene (lower-case)
Return only valid JSON matching this schema.
'''

images = ['comic.jpeg']

format_schema = {
    'type': 'object',
    'properties': {
        'panel_count': {'type': 'integer'},
        'character_count': {'type': 'integer'},
        'content_themes': {
            'type': 'array',
            'items': {'type': 'string'},
            'minItems': 3,
            'maxItems': 10,
        },
    },
    'required': ['panel_count', 'character_count', 'content_themes'],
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
