#!/usr/bin/env python3
"""
Script to test Azure OpenAI deployments individually
"""

import os
import requests
from dotenv import load_dotenv

def test_deployment(deployment_name, deployment_type="chat"):
    """Test a specific deployment"""
    load_dotenv()
    
    api_key = os.getenv('AZURE_OPENAI_API_KEY')
    endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
    api_version = os.getenv('AZURE_OPENAI_API_VERSION', '2024-06-01')
    
    if deployment_type == "chat":
        # Test chat completion
        url = f"{endpoint.rstrip('/')}/openai/deployments/{deployment_name}/chat/completions?api-version={api_version}"
        payload = {
            "messages": [{"role": "user", "content": "Hello"}],
            "max_tokens": 10
        }
    else:
        # Test embedding
        url = f"{endpoint.rstrip('/')}/openai/deployments/{deployment_name}/embeddings?api-version={api_version}"
        payload = {
            "input": "test text",
            "model": deployment_name
        }
    
    headers = {
        'api-key': api_key,
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        
        if response.status_code == 200:
            return True, "✅ Working"
        elif response.status_code == 404:
            return False, "❌ Deployment not found"
        elif response.status_code == 401:
            return False, "❌ Authentication failed"
        else:
            return False, f"❌ Error {response.status_code}: {response.text[:100]}"
            
    except Exception as e:
        return False, f"❌ Network error: {str(e)}"

def test_common_deployments():
    """Test common deployment names"""
    load_dotenv()
    
    print("🧪 Testing Azure OpenAI Deployments")
    print("=" * 50)
    
    current_chat = os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-35-turbo')
    current_embedding = os.getenv('AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME', 'text-embedding-ada-002')
    
    print(f"Current configuration:")
    print(f"  Chat deployment: {current_chat}")
    print(f"  Embedding deployment: {current_embedding}")
    print()
    
    # Test current deployments
    print("🔍 Testing Current Deployments:")
    chat_works, chat_status = test_deployment(current_chat, "chat")
    embedding_works, embedding_status = test_deployment(current_embedding, "embedding")
    
    print(f"  Chat ({current_chat}): {chat_status}")
    print(f"  Embedding ({current_embedding}): {embedding_status}")
    print()
    
    # If current deployments don't work, test common alternatives
    if not chat_works or not embedding_works:
        print("🔧 Testing Common Deployment Names:")
        
        common_chat_names = [
            'gpt-35-turbo',
            'gpt-4',
            'gpt-4o',
            'gpt-35-turbo-16k',
            'gpt-4-turbo'
        ]
        
        common_embedding_names = [
            'text-embedding-ada-002',
            'text-embedding-3-small',
            'text-embedding-3-large',
            'ada-002'
        ]
        
        print("\n  Chat Models:")
        working_chat = None
        for name in common_chat_names:
            works, status = test_deployment(name, "chat")
            print(f"    {name}: {status}")
            if works and not working_chat:
                working_chat = name
        
        print("\n  Embedding Models:")
        working_embedding = None
        for name in common_embedding_names:
            works, status = test_deployment(name, "embedding")
            print(f"    {name}: {status}")
            if works and not working_embedding:
                working_embedding = name
        
        # Provide recommendations
        print("\n💡 Recommendations:")
        if working_chat:
            print(f"  Use this chat deployment: {working_chat}")
        else:
            print("  ❌ No working chat deployments found")
            
        if working_embedding:
            print(f"  Use this embedding deployment: {working_embedding}")
        else:
            print("  ❌ No working embedding deployments found")
            
        if working_chat or working_embedding:
            print("\n📝 Update your .env file with the working deployment names above.")

if __name__ == "__main__":
    test_common_deployments()
