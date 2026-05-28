import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()


ollama_model = 'qwen3-vl:235b-instruct'

prompt = '''
Describe the scene depicted in this comic strip.
'''

images = ['comic.jpeg']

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

for part in client.chat(ollama_model, messages=messages, stream=True):
  print(part['message']['content'], end='', flush=True)
