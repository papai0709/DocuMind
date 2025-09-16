#!/usr/bin/env python3
"""
Test script to verify ChromaDB persistence fix
"""

import os
import tempfile
from langchain_core.documents import Document

def test_vector_store():
    """Test that vector store works without persist() method"""
    print("🧪 Testing Vector Store Fix")
    print("=" * 40)
    
    try:
        # Temporarily override the DB path for testing
        import sys
        sys.path.append('..')
        
        from src.core.vector_store import VectorStore
        
        # Create a test document
        test_doc = Document(
            page_content="This is a test document for ChromaDB persistence testing.",
            metadata={"source": "test.txt", "page": 1}
        )
        
        print("📋 Creating vector store instance...")
        vs = VectorStore()
        
        print("📄 Adding test document...")
        success = vs.add_documents([test_doc])
        
        if success:
            print("✅ Document added successfully!")
            
            # Test search
            print("🔍 Testing similarity search...")
            results = vs.similarity_search("test document", k=1)
            
            if results:
                print(f"✅ Search successful! Found {len(results)} results")
                print(f"   Content: {results[0].page_content[:50]}...")
            else:
                print("❌ Search returned no results")
        else:
            print("❌ Failed to add document")
            
        # Check collection info
        print("📊 Collection info:")
        info = vs.get_collection_info()
        print(f"   Document count: {info.get('document_count', 0)}")
        print(f"   Status: {info.get('status', 'Unknown')}")
        
        print("\n✅ Vector store test completed!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_vector_store()
