import streamlit as st
import os
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.document_processor import DocumentProcessor
from src.core.vector_store import VectorStore
from src.core.chatbot import ChatBot, ConversationHistory
from src.web.dashboard import render_token_dashboard
from src.core.config import (
    APP_TITLE, 
    APP_ICON, 
    USE_AZURE_OPENAI,
    USE_GITHUB_MODELS,
    AZURE_OPENAI_API_KEY,
    GITHUB_TOKEN,
    GITHUB_MODEL,
    OPENAI_API_KEY,
    DEFAULT_LLM_MODEL,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    SUPPORTED_FILE_TYPES
)

# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        border-bottom: 2px solid #f0f0f0;
        margin-bottom: 2rem;
    }
    .chat-container {
        height: 400px;
        overflow-y: auto;
        padding: 1rem;
        border: 1px solid #e0e0e0;
        border-radius: 5px;
        background-color: #fafafa;
    }
    .source-box {
        background-color: #f8f9fa;
        border-left: 4px solid #007bff;
        padding: 10px;
        margin: 5px 0;
        border-radius: 3px;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables."""
    if "vector_store" not in st.session_state:
        st.session_state.vector_store = None
    if "chatbot" not in st.session_state:
        st.session_state.chatbot = None
    if "conversation" not in st.session_state:
        st.session_state.conversation = ConversationHistory()
    if "documents_processed" not in st.session_state:
        st.session_state.documents_processed = False
    if "use_toon" not in st.session_state:
        st.session_state.use_toon = True
    if "toon_aggressive" not in st.session_state:
        st.session_state.toon_aggressive = False
    if "show_dashboard" not in st.session_state:
        st.session_state.show_dashboard = False

def check_api_key():
    """Check if API key is configured."""
    if USE_AZURE_OPENAI:
        if not AZURE_OPENAI_API_KEY or AZURE_OPENAI_API_KEY == "your_azure_openai_api_key_here":
            st.error("🔑 Please configure your Azure OpenAI API key in the .env file!")
            st.info("1. Copy .env.example to .env\n2. Add your Azure OpenAI configuration\n3. Restart the application")
            return False
        st.success("🔵 Using Azure OpenAI")
        return True
    elif USE_GITHUB_MODELS:
        if not GITHUB_TOKEN or not (GITHUB_TOKEN.startswith("github_pat_") or GITHUB_TOKEN.startswith("ghp_")):
            st.error("🔑 Please configure your GitHub token in the .env file!")
            st.info("1. Copy .env.example to .env\n2. Add your GITHUB_TOKEN\n3. Restart the application")
            return False
        st.success(f"🟣 Using GitHub Models ({GITHUB_MODEL})")
        return True
    else:
        if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
            st.error("🔑 Please configure your OpenAI API key in the .env file!")
            st.info("1. Copy .env.example to .env\n2. Add your OpenAI API key\n3. Restart the application")
            return False
        st.success("🟢 Using OpenAI")
        return True

def sidebar():
    """Create sidebar with document upload and settings."""
    st.sidebar.header("📚 Document Library")
    
    # File upload
    uploaded_files = st.sidebar.file_uploader(
        "Upload Documents",
        accept_multiple_files=True,
        type=[ext[1:] for ext in SUPPORTED_FILE_TYPES],  # Remove the dot
        help=f"Supported formats: {', '.join(SUPPORTED_FILE_TYPES)}"
    )
    
    # Process documents button
    if uploaded_files and st.sidebar.button("📖 Process Documents", type="primary"):
        process_documents(uploaded_files)
    
    st.sidebar.divider()
    
    # TOON Optimization Settings
    st.sidebar.header("⚡ TOON Optimization")
    
    use_toon = st.sidebar.toggle(
        "Enable TOON",
        value=st.session_state.use_toon,
        help="Token Oriented Object Notation reduces token usage by 20-40%"
    )

    toon_aggressive = st.sidebar.toggle(
        "Aggressive TOON",
        value=st.session_state.toon_aggressive,
        disabled=not use_toon,
        help="Force stronger compression for context to maximize token savings"
    )

    if use_toon != st.session_state.use_toon or toon_aggressive != st.session_state.toon_aggressive:
        st.session_state.use_toon = use_toon
        st.session_state.toon_aggressive = toon_aggressive
        # Reinitialize chatbot if it exists
        if st.session_state.chatbot and st.session_state.vector_store:
            st.session_state.chatbot = ChatBot(
                st.session_state.vector_store,
                use_toon=use_toon,
                toon_aggressive=toon_aggressive,
                max_context_tokens=1200
            )
            mode_label = "enabled" if use_toon else "disabled"
            aggressive_label = " (aggressive)" if use_toon and toon_aggressive else ""
            st.success(f"✅ TOON {mode_label}{aggressive_label}")
    
    if st.sidebar.button("📊 View Token Dashboard"):
        st.session_state.show_dashboard = not st.session_state.show_dashboard
    
    st.sidebar.divider()
    
    # Vector store information
    st.sidebar.header("🗄️ Database Info")
    if st.session_state.vector_store:
        info = st.session_state.vector_store.get_collection_info()
        st.sidebar.metric("Documents Stored", info["document_count"])
        st.sidebar.write(f"**Status:** {info['status']}")
    else:
        st.sidebar.write("No vector store initialized")
    
    # Database management
    st.sidebar.header("⚙️ Database Management")
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        if st.button("🗑️ Clear DB"):
            if st.session_state.vector_store:
                st.session_state.vector_store.clear_collection()
                st.session_state.documents_processed = False
                st.session_state.conversation.clear_history()
                st.rerun()
    
    with col2:
        if st.button("💥 Delete DB"):
            if st.session_state.vector_store:
                st.session_state.vector_store.delete_database()
                st.session_state.vector_store = None
                st.session_state.chatbot = None
                st.session_state.documents_processed = False
                st.session_state.conversation.clear_history()
                st.rerun()
    
    st.sidebar.divider()
    
    # Model settings
    st.sidebar.header("🤖 Model Settings")
    
    if USE_AZURE_OPENAI:
        # Azure OpenAI deployment names
        model_options = [AZURE_OPENAI_DEPLOYMENT_NAME, "gpt-4", "gpt-4-turbo"]
        st.sidebar.info("🔵 Using Azure OpenAI deployments")
    else:
        # Regular OpenAI model names
        model_options = ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"]
        st.sidebar.info("🟢 Using OpenAI models")
    
    selected_model = st.sidebar.selectbox(
        "Select Model",
        model_options,
        index=0
    )
    
    temperature = st.sidebar.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.1,
        help="Controls creativity. Lower values are more focused and deterministic."
    )
    
    if st.sidebar.button("🔄 Update Model"):
        if st.session_state.chatbot:
            st.session_state.chatbot.update_model(selected_model, temperature)
    
    # Clear conversation
    if st.sidebar.button("🧹 Clear Chat"):
        st.session_state.conversation.clear_history()
        st.rerun()

def process_documents(uploaded_files):
    """Process uploaded documents and add them to the vector store."""
    try:
        # Initialize document processor
        processor = DocumentProcessor()
        
        # Process all uploaded files
        all_chunks = processor.process_multiple_files(uploaded_files)
        
        if all_chunks:
            # Initialize vector store if not already done
            if st.session_state.vector_store is None:
                st.session_state.vector_store = VectorStore()
            
            # Add documents to vector store
            if st.session_state.vector_store.add_documents(all_chunks):
                # Initialize chatbot with TOON setting
                st.session_state.chatbot = ChatBot(
                    st.session_state.vector_store, 
                    use_toon=st.session_state.use_toon,
                    toon_aggressive=st.session_state.toon_aggressive,
                    max_context_tokens=1200
                )
                st.session_state.documents_processed = True
                
                st.success(f"🎉 Successfully processed {len(uploaded_files)} files and created {len(all_chunks)} document chunks!")
            else:
                st.error("❌ Failed to add documents to vector store.")
        else:
            st.error("❌ No documents were successfully processed.")
            
    except Exception as e:
        st.error(f"❌ Error processing documents: {str(e)}")

def main_chat_interface():
    """Main chat interface."""
    st.markdown('<div class="main-header">', unsafe_allow_html=True)
    st.title(f"{APP_ICON} {APP_TITLE}")
    st.markdown("Ask questions about your uploaded documents!")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Check if documents are processed
    if not st.session_state.documents_processed:
        st.info("👈 Please upload and process some documents in the sidebar to start chatting!")
        return
    
    # Display conversation history
    st.session_state.conversation.display_messages()
    
    # Chat input
    if prompt := st.chat_input("Ask a question about your documents..."):
        # Add user message to history
        st.session_state.conversation.add_message("user", prompt)
        
        # Display user message
        with st.chat_message("user"):
            st.write(prompt)
        
        # Get bot response
        if st.session_state.chatbot:
            response = st.session_state.chatbot.ask_question(prompt)
            
            # Add assistant message to history
            st.session_state.conversation.add_message(
                "assistant", 
                response["answer"], 
                response["source_documents"],
                response.get("token_stats")
            )
            
            # Display assistant message
            with st.chat_message("assistant"):
                st.write(response["answer"])
                
                # Show sources if available
                if response["source_documents"]:
                    with st.expander("📄 Sources"):
                        for i, source in enumerate(response["source_documents"]):
                            st.markdown(f"""
                            <div class="source-box">
                                <strong>Source {i+1}:</strong> {source.metadata.get('source', 'Unknown')}<br>
                                <em>Content preview:</em> {source.page_content[:200]}...
                            </div>
                            """, unsafe_allow_html=True)
        else:
            st.error("❌ Chatbot not initialized. Please try processing documents again.")

def main():
    """Main application function."""
    # Initialize session state
    initialize_session_state()
    
    # Check API key
    if not check_api_key():
        return
    
    # Show dashboard if toggled
    if st.session_state.show_dashboard:
        render_token_dashboard()
        st.markdown("---")
    
    # Create sidebar
    sidebar()
    
    # Main chat interface
    main_chat_interface()

if __name__ == "__main__":
    main()
