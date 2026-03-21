import os
import shutil
from typing import List, Optional
import streamlit as st
import chromadb
from chromadb.config import Settings
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, AzureOpenAIEmbeddings
from langchain_core.documents import Document
from .config import (
    CHROMA_DB_PATH, 
    DEFAULT_EMBEDDING_MODEL, 
    USE_AZURE_OPENAI,
    USE_GITHUB_MODELS,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME,
    GITHUB_TOKEN,
    GITHUB_ENDPOINT,
    OPENAI_API_KEY
)


class VectorStore:
    """Manages vector storage and retrieval using ChromaDB."""
    
    def __init__(self):
        self.db_path = CHROMA_DB_PATH
        self.provider_name = "Unknown"
        
        # Initialize embeddings based on configuration
        if USE_AZURE_OPENAI:
            self.provider_name = "Azure OpenAI"
            self.embeddings = AzureOpenAIEmbeddings(
                azure_deployment=AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME,
                openai_api_version=AZURE_OPENAI_API_VERSION,
                azure_endpoint=AZURE_OPENAI_ENDPOINT,
                api_key=AZURE_OPENAI_API_KEY
            )
            st.info("🔵 Using Azure OpenAI Embeddings")
        elif USE_GITHUB_MODELS:
            self.provider_name = "GitHub Models"
            self.embeddings = OpenAIEmbeddings(
                model=DEFAULT_EMBEDDING_MODEL,
                openai_api_key=GITHUB_TOKEN,
                openai_api_base=GITHUB_ENDPOINT
            )
            st.info("🟣 Using GitHub Models Embeddings")
        else:
            self.provider_name = "OpenAI"
            self.embeddings = OpenAIEmbeddings(
                model=DEFAULT_EMBEDDING_MODEL,
                openai_api_key=OPENAI_API_KEY
            )
            st.info("🟢 Using OpenAI Embeddings")
            
        self.vectorstore = None
        self.collection_name = "document_collection"
        
        # Initialize ChromaDB
        self._initialize_db()
    
    def _initialize_db(self):
        """Initialize the ChromaDB vector store."""
        try:
            # Create directory if it doesn't exist
            os.makedirs(self.db_path, exist_ok=True)
            
            # Initialize ChromaDB client
            self.client = chromadb.PersistentClient(path=self.db_path)
            
            # Initialize Chroma vectorstore
            self.vectorstore = Chroma(
                collection_name=self.collection_name,
                embedding_function=self.embeddings,
                client=self.client,
                persist_directory=self.db_path
            )
            
        except Exception as e:
            st.error(f"Error initializing vector store: {str(e)}")
            raise e
    
    def add_documents(self, documents: List[Document]) -> bool:
        """Add documents to the vector store."""
        try:
            if not documents:
                st.warning("No documents to add to the vector store.")
                return False

            with st.spinner("Creating embeddings and storing documents..."):
                # Add documents to the vector store
                self.vectorstore.add_documents(documents)
                
                # Note: In newer ChromaDB versions, persistence is automatic
                # No need to call persist() explicitly
                
            st.success(f"✅ Successfully added {len(documents)} document chunks to the vector store.")
            return True
            
        except Exception as e:
            err_text = str(e)
            if "401" in err_text or "Bad credentials" in err_text or "unauthorized" in err_text.lower():
                st.error(
                    "Authentication failed while creating embeddings "
                    f"(provider: {self.provider_name}). Check your API key/token and selected provider."
                )
                if self.provider_name == "GitHub Models":
                    st.info("For GitHub Models, use a valid PAT (for example `github_pat_...`) with model access.")
            st.error(f"Error adding documents to vector store: {err_text}")
            return False
    
    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """Perform similarity search and return relevant documents."""
        try:
            if not self.vectorstore:
                st.error("Vector store not initialized.")
                return []
            
            # Perform similarity search
            docs = self.vectorstore.similarity_search(query, k=k)
            return docs
            
        except Exception as e:
            st.error(f"Error performing similarity search: {str(e)}")
            return []
    
    def get_retriever(self, search_kwargs: dict = None):
        """Get a retriever object for the vector store."""
        if search_kwargs is None:
            search_kwargs = {"k": 4}
        
        if not self.vectorstore:
            st.error("Vector store not initialized.")
            return None
        
        return self.vectorstore.as_retriever(search_kwargs=search_kwargs)
    
    def get_collection_info(self) -> dict:
        """Get information about the current collection."""
        try:
            if not self.vectorstore:
                return {"document_count": 0, "status": "Not initialized"}
            
            # Get collection from ChromaDB client
            collection = self.client.get_collection(self.collection_name)
            count = collection.count()
            
            return {
                "document_count": count,
                "status": "Active",
                "collection_name": self.collection_name
            }
            
        except Exception as e:
            return {"document_count": 0, "status": f"Error: {str(e)}"}
    
    def clear_collection(self) -> bool:
        """Clear all documents from the collection."""
        try:
            if self.vectorstore:
                # Delete the existing collection
                try:
                    self.client.delete_collection(self.collection_name)
                except:
                    pass  # Collection might not exist
                
                # Recreate the collection
                self.vectorstore = Chroma(
                    collection_name=self.collection_name,
                    embedding_function=self.embeddings,
                    client=self.client,
                    persist_directory=self.db_path
                )
                
            st.success("✅ Vector store cleared successfully.")
            return True
            
        except Exception as e:
            st.error(f"Error clearing vector store: {str(e)}")
            return False
    
    def delete_database(self) -> bool:
        """Delete the entire database directory."""
        try:
            if os.path.exists(self.db_path):
                shutil.rmtree(self.db_path)
                st.success("✅ Database deleted successfully.")
                
                # Reinitialize
                self._initialize_db()
                return True
            else:
                st.info("Database directory doesn't exist.")
                return True
                
        except Exception as e:
            st.error(f"Error deleting database: {str(e)}")
            return False
