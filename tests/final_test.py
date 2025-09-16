import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('AZURE_OPENAI_API_KEY')
endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
chat_deployment = os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME')
embedding_deployment = os.getenv('AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME')

print("Final Azure OpenAI Configuration Test")
print("=" * 40)
print(f"Endpoint: {endpoint}")
print(f"Chat deployment: {chat_deployment}")
print(f"Embedding deployment: {embedding_deployment}")
print()

headers = {'api-key': api_key, 'Content-Type': 'application/json'}

# Test chat deployment
print("Testing chat deployment...")
url1 = f"{endpoint.rstrip('/')}/openai/deployments/{chat_deployment}/chat/completions?api-version=2024-06-01"
payload1 = {"messages": [{"role": "user", "content": "Hello"}], "max_tokens": 10}

try:
    response1 = requests.post(url1, json=payload1, headers=headers)
    if response1.status_code == 200:
        print(f"✅ Chat deployment ({chat_deployment}): WORKING")
    else:
        print(f"❌ Chat deployment ({chat_deployment}): {response1.status_code}")
except Exception as e:
    print(f"❌ Chat test failed: {e}")

# Test embedding deployment
print("Testing embedding deployment...")
url2 = f"{endpoint.rstrip('/')}/openai/deployments/{embedding_deployment}/embeddings?api-version=2024-06-01"
payload2 = {"input": "test", "model": embedding_deployment}

try:
    response2 = requests.post(url2, json=payload2, headers=headers)
    if response2.status_code == 200:
        print(f"✅ Embedding deployment ({embedding_deployment}): WORKING")
    else:
        print(f"❌ Embedding deployment ({embedding_deployment}): {response2.status_code}")
except Exception as e:
    print(f"❌ Embedding test failed: {e}")

print("\n🎯 Configuration Status:")
if response1.status_code == 200 and response2.status_code == 200:
    print("✅ Both deployments are working! Your chatbot should work now.")
else:
    print("❌ Some deployments are not working. Check the errors above.")
