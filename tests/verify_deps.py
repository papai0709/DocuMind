#!/usr/bin/env python3
"""
Quick dependency check for Document Chatbot
Run this to verify all required packages are installed correctly.
"""

import sys
import importlib

def check_package(package_name, import_name=None, optional=False):
    """Check if a package can be imported."""
    if import_name is None:
        import_name = package_name
    
    try:
        importlib.import_module(import_name)
        status = "✅"
        message = "OK"
    except ImportError as e:
        status = "⚠️" if optional else "❌"
        message = f"Missing: {e}"
    except Exception as e:
        status = "⚠️"
        message = f"Error: {e}"
    
    print(f"{status} {package_name:20} - {message}")
    return status == "✅"

def main():
    """Main verification function."""
    print("🔍 Document Chatbot - Dependency Check")
    print("=" * 50)
    
    # Core packages
    print("\n📦 Core Framework:")
    core_ok = all([
        check_package("streamlit"),
        check_package("flask"),
        check_package("python-dotenv", "dotenv"),
    ])
    
    # LangChain packages
    print("\n🔗 LangChain:")
    langchain_ok = all([
        check_package("langchain"),
        check_package("langchain-openai", "langchain_openai"),
        check_package("langchain-community", "langchain_community"),
        check_package("langchain-chroma", "langchain_chroma"),
    ])
    
    # AI/ML packages
    print("\n🤖 AI/ML:")
    ai_ok = all([
        check_package("openai"),
        check_package("tiktoken"),
        check_package("sentence-transformers", "sentence_transformers"),
        check_package("transformers"),
        check_package("langchain-openai", "langchain_openai"),
    ])
    
    # Vector databases
    print("\n🗄️ Vector Databases:")
    vector_ok = all([
        check_package("chromadb"),
        check_package("faiss-cpu", "faiss", optional=True),
    ])
    
    # Document processing
    print("\n📄 Document Processing:")
    doc_ok = all([
        check_package("PyPDF2"),
        check_package("python-docx", "docx"),
    ])
    
    # Utilities
    print("\n🛠️ Utilities:")
    util_ok = all([
        check_package("requests"),
        check_package("pandas"),
        check_package("numpy"),
        check_package("pydantic"),
    ])
    
    # Optional packages
    print("\n🔧 Optional:")
    check_package("torch", optional=True)
    check_package("rich", optional=True)
    check_package("streamlit-chat", "streamlit_chat", optional=True)
    
    # Overall status
    print("\n" + "=" * 50)
    all_critical_ok = all([core_ok, langchain_ok, ai_ok, vector_ok, doc_ok, util_ok])
    
    if all_critical_ok:
        print("🎉 All critical dependencies are installed!")
        print("✅ Your Document Chatbot is ready to use.")
        print("\nNext steps:")
        print("1. Configure your OpenAI API key in .env")
        print("2. Run: python launcher.py --ui streamlit")
    else:
        print("❌ Some critical dependencies are missing.")
        print("💡 Try running: pip install -r requirements.txt")
        print("📖 See INSTALLATION.md for detailed instructions")
    
    print("=" * 50)
    return 0 if all_critical_ok else 1

if __name__ == "__main__":
    sys.exit(main())
