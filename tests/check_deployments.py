#!/usr/bin/env python3
"""
Script to check available deployments in Azure OpenAI resource
"""

import os
import requests
from dotenv import load_dotenv

def check_azure_deployments():
    """Check what deployments are available in the Azure OpenAI resource"""
    load_dotenv()
    
    api_key = os.getenv('AZURE_OPENAI_API_KEY')
    endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
    api_version = os.getenv('AZURE_OPENAI_API_VERSION', '2024-02-01')
    
    if not api_key or not endpoint:
        print("❌ Azure OpenAI credentials not found in .env file")
        return
    
    print("🔍 Checking Azure OpenAI Deployments")
    print("=" * 50)
    print(f"Endpoint: {endpoint}")
    print(f"API Version: {api_version}")
    print()
    
    # Construct the URL for listing deployments
    url = f"{endpoint.rstrip('/')}/openai/deployments?api-version={api_version}"
    
    headers = {
        'api-key': api_key,
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            deployments = response.json()
            
            if 'data' in deployments and deployments['data']:
                print("✅ Available Deployments:")
                print("-" * 30)
                
                chat_deployments = []
                embedding_deployments = []
                
                for deployment in deployments['data']:
                    name = deployment.get('id', 'Unknown')
                    model = deployment.get('model', 'Unknown')
                    status = deployment.get('status', 'Unknown')
                    
                    print(f"📋 Name: {name}")
                    print(f"   Model: {model}")
                    print(f"   Status: {status}")
                    print()
                    
                    # Categorize deployments
                    if 'gpt' in model.lower():
                        chat_deployments.append(name)
                    elif 'embedding' in model.lower() or 'ada' in model.lower():
                        embedding_deployments.append(name)
                
                print("\n🎯 Recommended Configuration:")
                print("-" * 30)
                
                if chat_deployments:
                    print(f"AZURE_OPENAI_DEPLOYMENT_NAME={chat_deployments[0]}")
                else:
                    print("⚠️  No chat model deployments found")
                
                if embedding_deployments:
                    print(f"AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME={embedding_deployments[0]}")
                else:
                    print("⚠️  No embedding model deployments found")
                    print("💡 You may need to create an embedding deployment in Azure OpenAI Studio")
                
            else:
                print("⚠️  No deployments found in this resource")
                print("💡 You may need to create deployments in Azure OpenAI Studio")
        
        else:
            print(f"❌ Error checking deployments: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 401:
                print("💡 Check your API key")
            elif response.status_code == 404:
                print("💡 Check your endpoint URL")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    check_azure_deployments()
