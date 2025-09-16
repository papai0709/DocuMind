import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('AZURE_OPENAI_API_KEY')
endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')

print("Testing common chat deployment names...")

common_names = [
    'gpt-35-turbo',
    'gpt-4',
    'gpt-4o', 
    'gpt-35-turbo-16k',
    'gpt-4-turbo',
    'gpt4',
    'gpt35',
    'chatgpt'
]

headers = {'api-key': api_key, 'Content-Type': 'application/json'}
payload = {"messages": [{"role": "user", "content": "Hello"}], "max_tokens": 10}

for name in common_names:
    url = f"{endpoint.rstrip('/')}/openai/deployments/{name}/chat/completions?api-version=2024-06-01"
    try:
        response = requests.post(url, json=payload, headers=headers)
        status = "✅ WORKS" if response.status_code == 200 else f"❌ {response.status_code}"
        print(f"{name:20} : {status}")
    except Exception as e:
        print(f"{name:20} : ❌ Error: {e}")
