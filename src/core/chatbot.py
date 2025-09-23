from typing import List, Optional
import streamlit as st
from langchain_openai import ChatOpenAI, AzureChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_core.documents import Document
from .vector_store import VectorStore
from .config import (
    DEFAULT_LLM_MODEL, 
    USE_AZURE_OPENAI,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    OPENAI_API_KEY
)


class ChatBot:
    """Main chatbot class that handles question answering."""
    
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store
        
        # Initialize LLM based on configuration
        if USE_AZURE_OPENAI:
            self.llm = AzureChatOpenAI(
                azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
                openai_api_version=AZURE_OPENAI_API_VERSION,
                azure_endpoint=AZURE_OPENAI_ENDPOINT,
                api_key=AZURE_OPENAI_API_KEY,
                temperature=0.1
            )
            st.info("🔵 Using Azure ChatOpenAI")
        else:
            self.llm = ChatOpenAI(
                model_name=DEFAULT_LLM_MODEL,
                temperature=0.1,
                openai_api_key=OPENAI_API_KEY
            )
            st.info("🟢 Using ChatOpenAI")
            
        self.qa_chain = None
        self._setup_qa_chain()
    
    def _setup_qa_chain(self):
        """Set up the question-answering chain."""
        # Custom prompt template
        prompt_template = """Use the following pieces of context to answer the question at the end. 
        If you don't know the answer based on the provided context, just say that you don't know, 
        don't try to make up an answer.

        Context:
        {context}

        Question: {question}

        Answer: """
        
        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        # Get retriever from vector store
        retriever = self.vector_store.get_retriever(search_kwargs={"k": 4})
        
        if retriever:
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=retriever,
                chain_type_kwargs={"prompt": PROMPT},
                return_source_documents=True
            )
    
    def ask_question(self, question: str) -> dict:
        """Ask a question and get an answer with source documents."""
        if not self.qa_chain:
            return {
                "answer": "Sorry, the chatbot is not properly initialized. Please make sure you have uploaded and processed some documents first.",
                "source_documents": []
            }
        
        try:
            with st.spinner("Thinking..."):
                response = self.qa_chain.invoke({"query": question})
                
            return {
                "answer": response["result"],
                "source_documents": response.get("source_documents", [])
            }
            
        except Exception as e:
            return {
                "answer": f"Sorry, I encountered an error while processing your question: {str(e)}",
                "source_documents": []
            }
    
    def get_relevant_documents(self, question: str, k: int = 4) -> List[Document]:
        """Get relevant documents for a question without generating an answer."""
        return self.vector_store.similarity_search(question, k=k)
    
    def update_model(self, model_name: str, temperature: float = 0.1):
        """Update the LLM model and temperature."""
        try:
            if USE_AZURE_OPENAI:
                self.llm = AzureChatOpenAI(
                    azure_deployment=model_name,  # In Azure, this is the deployment name
                    openai_api_version=AZURE_OPENAI_API_VERSION,
                    azure_endpoint=AZURE_OPENAI_ENDPOINT,
                    api_key=AZURE_OPENAI_API_KEY,
                    temperature=temperature
                )
            else:
                self.llm = ChatOpenAI(
                    model_name=model_name,
                    temperature=temperature,
                    openai_api_key=OPENAI_API_KEY
                )
            self._setup_qa_chain()
            st.success(f"✅ Model updated to {model_name}")
            
        except Exception as e:
            st.error(f"Error updating model: {str(e)}")


class ConversationHistory:
    """Manages conversation history for the chatbot."""
    
    def __init__(self):
        if "messages" not in st.session_state:
            st.session_state.messages = []
    
    def add_message(self, role: str, content: str, sources: List[Document] = None):
        """Add a message to the conversation history."""
        message = {
            "role": role,
            "content": content,
            "sources": sources or []
        }
        st.session_state.messages.append(message)
    
    def get_messages(self) -> List[dict]:
        """Get all messages in the conversation."""
        return st.session_state.messages
    
    def clear_history(self):
        """Clear the conversation history."""
        st.session_state.messages = []
        st.success("✅ Conversation history cleared.")
    
    def display_messages(self):
        """Display all messages in the chat interface."""
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])
                
                # Show sources if available
                if message["role"] == "assistant" and message.get("sources"):
                    with st.expander("📄 Sources"):
                        for i, source in enumerate(message["sources"]):
                            st.write(f"**Source {i+1}:** {source.metadata.get('source', 'Unknown')}")
                            st.write(f"*Content preview:* {source.page_content[:200]}...")
                            st.divider()
