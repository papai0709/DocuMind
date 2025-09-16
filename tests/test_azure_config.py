#!/usr/bin/env python3
"""
Test script to verify Azure OpenAI configuration
"""

import os
from dotenv import load_dotenv

def test_azure_config():
    """Test Azure OpenAI configuration"""
    load_dotenv()
    
    print("🧪 Testing Azure OpenAI Configuration")
    print("=" * 50)
    
    # Check if Azure OpenAI is enabled
    use_azure = os.getenv('USE_AZURE_OPENAI', 'false').lower() == 'true'
    print(f"📊 Azure OpenAI Enabled: {use_azure}")
    
    if use_azure:
        print("\n🔵 Azure OpenAI Configuration:")
        azure_key = os.getenv('AZURE_OPENAI_API_KEY')
        azure_endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
        azure_version = os.getenv('AZURE_OPENAI_API_VERSION')
        chat_deployment = os.getenv('AZURE_CHAT_DEPLOYMENT_NAME')
        embedding_deployment = os.getenv('AZURE_EMBEDDING_DEPLOYMENT_NAME')
        
        print(f"  API Key: {'✅ Set' if azure_key else '❌ Missing'}")
        print(f"  Endpoint: {'✅ Set' if azure_endpoint else '❌ Missing'}")
        print(f"  API Version: {azure_version or '❌ Missing'}")
        print(f"  Chat Deployment: {chat_deployment or '❌ Missing'}")
        print(f"  Embedding Deployment: {embedding_deployment or '❌ Missing'}")
        
        if all([azure_key, azure_endpoint, azure_version, chat_deployment, embedding_deployment]):
            print("\n✅ Azure OpenAI configuration is complete!")
        else:
            print("\n❌ Azure OpenAI configuration is incomplete!")
            
    else:
        print("\n🟡 OpenAI Configuration:")
        openai_key = os.getenv('OPENAI_API_KEY')
        print(f"  API Key: {'✅ Set' if openai_key else '❌ Missing'}")
        
        if openai_key:
            print("\n✅ OpenAI configuration is complete!")
        else:
            print("\n❌ OpenAI configuration is incomplete!")
    
    # Test importing Azure OpenAI classes
    print("\n🔍 Testing Imports:")
    try:
        from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
        print("✅ Azure OpenAI classes imported successfully")
    except ImportError as e:
        print(f"❌ Azure OpenAI import failed: {e}")
    
    try:
        from langchain_openai import ChatOpenAI, OpenAIEmbeddings
        print("✅ OpenAI classes imported successfully")
    except ImportError as e:
        print(f"❌ OpenAI import failed: {e}")
    
    # Test config module
    print("\n🔧 Testing Config Module:")
    try:
        from config import (
            USE_AZURE_OPENAI, AZURE_OPENAI_API_KEY, AZURE_OPENAI_ENDPOINT,
            OPENAI_API_KEY, PRIMARY_API_KEY
        )
        print("✅ Config module imported successfully")
        
        # Test if config can determine which API to use
        print(f"  Azure OpenAI detected: {USE_AZURE_OPENAI}")
        print(f"  Primary API key set: {'✅ Yes' if PRIMARY_API_KEY else '❌ No'}")
            
    except Exception as e:
        print(f"❌ Config module test failed: {e}")
    
    print("\n" + "=" * 50)
    print("🏁 Configuration test complete!")

if __name__ == "__main__":
    test_azure_config()
