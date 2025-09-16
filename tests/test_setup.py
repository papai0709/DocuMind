"""
Test suite for Document Chatbot
Run this file to test the core functionality of the chatbot.
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all required packages can be imported."""
    print("🧪 Testing imports...")
    
    try:
        import streamlit
        print("  ✅ Streamlit imported")
    except ImportError as e:
        print(f"  ❌ Streamlit import failed: {e}")
        return False
    
    try:
        import langchain
        print("  ✅ LangChain imported")
    except ImportError as e:
        print(f"  ❌ LangChain import failed: {e}")
        return False
    
    try:
        import chromadb
        print("  ✅ ChromaDB imported")
    except ImportError as e:
        print(f"  ❌ ChromaDB import failed: {e}")
        return False
    
    try:
        import openai
        print("  ✅ OpenAI imported")
    except ImportError as e:
        print(f"  ❌ OpenAI import failed: {e}")
        return False
    
    try:
        # Add parent directory to path for imports
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
        from src.core.document_processor import DocumentProcessor
        print("  ✅ DocumentProcessor imported")
    except ImportError as e:
        print(f"  ❌ DocumentProcessor import failed: {e}")
        return False
    
    try:
        from src.core.vector_store import VectorStore
        print("  ✅ VectorStore imported")
    except ImportError as e:
        print(f"  ❌ VectorStore import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration loading."""
    print("\n🔧 Testing configuration...")
    
    try:
        from src.core import config
        print("  ✅ Configuration module loaded")
        
        # Check if .env file exists
        if os.path.exists(".env"):
            print("  ✅ .env file found")
        else:
            print("  ⚠️  .env file not found (using defaults)")
        
        # Check API key (without revealing it)
        if hasattr(config, 'OPENAI_API_KEY') and config.OPENAI_API_KEY:
            if config.OPENAI_API_KEY != "your_openai_api_key_here":
                print("  ✅ OpenAI API key configured")
            else:
                print("  ⚠️  OpenAI API key not configured")
        else:
            print("  ❌ OpenAI API key not found")
        
        return True
    except Exception as e:
        print(f"  ❌ Configuration test failed: {e}")
        return False

def test_document_processor():
    """Test document processing functionality."""
    print("\n📄 Testing document processor...")
    
    try:
        # Add parent directory to path for imports
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
        from src.core.document_processor import DocumentProcessor
        processor = DocumentProcessor()
        print("  ✅ DocumentProcessor initialized")
        
        # Test with a sample text file
        test_content = "This is a test document for the chatbot system."
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(test_content)
            temp_file = f.name
        
        try:
            # Create a mock uploaded file object
            class MockFile:
                def __init__(self, path, content):
                    self.name = os.path.basename(path)
                    self.size = len(content.encode())
                    self._content = content.encode()
                
                def getbuffer(self):
                    return self._content
            
            mock_file = MockFile(temp_file, test_content)
            
            # Test validation
            if processor.validate_file(mock_file):
                print("  ✅ File validation works")
            else:
                print("  ❌ File validation failed")
                return False
            
        finally:
            # Clean up
            if os.path.exists(temp_file):
                os.unlink(temp_file)
        
        return True
    except Exception as e:
        print(f"  ❌ Document processor test failed: {e}")
        return False

def test_vector_store():
    """Test vector store functionality (without API calls)."""
    print("\n🗃️ Testing vector store initialization...")
    
    try:
        # Test ChromaDB import and basic setup
        import chromadb
        
        # Create a temporary directory for testing
        test_db_path = tempfile.mkdtemp()
        
        try:
            # Test ChromaDB client creation
            client = chromadb.PersistentClient(path=test_db_path)
            print("  ✅ ChromaDB client created")
            
            # Test collection creation
            collection = client.get_or_create_collection("test_collection")
            print("  ✅ ChromaDB collection created")
            
        finally:
            # Clean up
            if os.path.exists(test_db_path):
                shutil.rmtree(test_db_path)
        
        return True
    except Exception as e:
        print(f"  ❌ Vector store test failed: {e}")
        return False

def test_file_structure():
    """Test if all required files are present."""
    print("\n📁 Testing file structure...")
    
    required_files = [
        "app.py",
        "config.py",
        "document_processor.py",
        "vector_store.py",
        "chatbot.py",
        "requirements.txt",
        "README.md",
        ".env.example"
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (missing)")
            missing_files.append(file)
    
    return len(missing_files) == 0

def main():
    """Run all tests."""
    print("🤖 Document Chatbot Test Suite")
    print("=" * 50)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Package Imports", test_imports),
        ("Configuration", test_config),
        ("Document Processor", test_document_processor),
        ("Vector Store", test_vector_store),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name} test...")
        try:
            if test_func():
                print(f"✅ {test_name} test passed")
                passed += 1
            else:
                print(f"❌ {test_name} test failed")
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to use.")
        print("\nNext steps:")
        print("1. Make sure your OpenAI API key is configured in .env")
        print("2. Run: streamlit run app.py")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    
    print("=" * 50)
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
