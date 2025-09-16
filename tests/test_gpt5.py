import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('AZURE_OPENAI_API_KEY')
endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')

print("Testing gpt-5-chat deployment...")

url = f"{endpoint.rstrip('/')}/openai/deployments/gpt-5-chat/chat/completions?api-version=2024-06-01"
payload = {"messages": [{"role": "user", "content": "Hello"}], "max_tokens": 10}
headers = {'api-key': api_key, 'Content-Type': 'application/json'}

try:
    response = requests.post(url, json=payload, headers=headers)
    if response.status_code == 200:
        print("✅ gpt-5-chat: WORKS!")
        print("This deployment is available and working.")
    else:
        print(f"❌ gpt-5-chat: {response.status_code}")
        if response.status_code == 404:
            print("Deployment not found.")
        else:
            print(f"Error response: {response.text}")
except Exception as e:
    print(f"❌ Error testing gpt-5-chat: {e}")
