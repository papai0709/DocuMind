import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('AZURE_OPENAI_API_KEY')
endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')

print("Testing Azure OpenAI deployments...")
print(f"Endpoint: {endpoint}")

# Test chat deployment
url = f"{endpoint.rstrip('/')}/openai/deployments/gpt-35-turbo/chat/completions?api-version=2024-06-01"
payload = {"messages": [{"role": "user", "content": "Hello"}], "max_tokens": 10}
headers = {'api-key': api_key, 'Content-Type': 'application/json'}

try:
    response = requests.post(url, json=payload, headers=headers)
    print(f"Chat deployment (gpt-35-turbo): {response.status_code}")
    if response.status_code != 200:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Chat test failed: {e}")

# Test embedding deployment
url2 = f"{endpoint.rstrip('/')}/openai/deployments/text-embedding-ada-002/embeddings?api-version=2024-06-01"
payload2 = {"input": "test", "model": "text-embedding-ada-002"}

try:
    response2 = requests.post(url2, json=payload2, headers=headers)
    print(f"Embedding deployment (text-embedding-ada-002): {response2.status_code}")
    if response2.status_code != 200:
        print(f"Error: {response2.text}")
except Exception as e:
    print(f"Embedding test failed: {e}")
