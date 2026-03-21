from flask import Flask, request, jsonify, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
import os
import json
import sys
from datetime import datetime
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.document_processor import DocumentProcessor
from src.core.vector_store import VectorStore
from src.core.chatbot import ChatBot
from src.core.config import (
    USE_AZURE_OPENAI,
    USE_GITHUB_MODELS,
    AZURE_OPENAI_API_KEY,
    GITHUB_TOKEN,
    GITHUB_MODEL,
    OPENAI_API_KEY,
    SUPPORTED_FILE_TYPES, 
    MAX_FILE_SIZE_MB
)

app = Flask(__name__, template_folder='templates')
app.secret_key = 'your-secret-key-change-this'  # Change this in production

# Global variables for storing chatbot components
vector_store = None
chatbot = None
conversation_history = []

# Configure upload settings
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE_MB * 1024 * 1024  # MB to bytes

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in [ext[1:] for ext in SUPPORTED_FILE_TYPES]

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle file uploads."""
    global vector_store, chatbot
    
    if 'files' not in request.files:
        return jsonify({'error': 'No files selected'}), 400
    
    files = request.files.getlist('files')
    
    if not files or all(file.filename == '' for file in files):
        return jsonify({'error': 'No files selected'}), 400
    
    processed_files = []
    errors = []
    
    try:
        # Initialize document processor
        processor = DocumentProcessor()
        all_chunks = []
        
        for file in files:
            if file and allowed_file(file.filename):
                # Save file temporarily
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                try:
                    # Create a mock uploaded file object for processing
                    class MockFile:
                        def __init__(self, path, filename):
                            self.name = filename
                            with open(path, 'rb') as f:
                                self._content = f.read()
                            self.size = len(self._content)
                        
                        def getbuffer(self):
                            return self._content
                    
                    mock_file = MockFile(filepath, filename)
                    
                    # Process the file
                    chunks = processor.process_uploaded_file(mock_file)
                    if chunks:
                        all_chunks.extend(chunks)
                        processed_files.append(filename)
                    else:
                        errors.append(f"Failed to process {filename}")
                
                except Exception as e:
                    errors.append(f"Error processing {filename}: {str(e)}")
                
                finally:
                    # Clean up uploaded file
                    if os.path.exists(filepath):
                        os.remove(filepath)
            else:
                errors.append(f"File type not supported: {file.filename}")
        
        if all_chunks:
            # Initialize vector store if not already done
            if vector_store is None:
                vector_store = VectorStore()
            
            # Add documents to vector store
            if vector_store.add_documents(all_chunks):
                # Initialize chatbot
                chatbot = ChatBot(vector_store)
                
                return jsonify({
                    'success': True,
                    'message': f'Successfully processed {len(processed_files)} files',
                    'processed_files': processed_files,
                    'errors': errors,
                    'chunks_created': len(all_chunks)
                })
            else:
                return jsonify({'error': 'Failed to add documents to vector store'}), 500
        else:
            return jsonify({'error': 'No documents were successfully processed'}), 400
    
    except Exception as e:
        return jsonify({'error': f'Error processing files: {str(e)}'}), 500

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages."""
    global chatbot, conversation_history
    
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'error': 'No message provided'}), 400
    
    user_message = data['message']
    
    if not chatbot:
        return jsonify({'error': 'Chatbot not initialized. Please upload documents first.'}), 400
    
    try:
        # Get response from chatbot
        response = chatbot.ask_question(user_message)
        
        # Add to conversation history
        conversation_entry = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'bot_response': response['answer'],
            'sources': [
                {
                    'source': doc.metadata.get('source', 'Unknown'),
                    'content_preview': doc.page_content[:200] + '...'
                }
                for doc in response['source_documents']
            ]
        }
        conversation_history.append(conversation_entry)
        
        return jsonify({
            'success': True,
            'response': response['answer'],
            'sources': conversation_entry['sources']
        })
    
    except Exception as e:
        return jsonify({'error': f'Error generating response: {str(e)}'}), 500

@app.route('/history')
def get_history():
    """Get conversation history."""
    return jsonify({'history': conversation_history})

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear conversation history."""
    global conversation_history
    conversation_history = []
    return jsonify({'success': True, 'message': 'History cleared'})

@app.route('/status')
def get_status():
    """Get system status."""
    global vector_store, chatbot
    
    # Check if any valid API key is configured
    api_configured = False
    if USE_AZURE_OPENAI and AZURE_OPENAI_API_KEY and AZURE_OPENAI_API_KEY != "your_azure_openai_api_key_here":
        api_configured = True
    elif USE_GITHUB_MODELS and GITHUB_TOKEN and (GITHUB_TOKEN.startswith("github_pat_") or GITHUB_TOKEN.startswith("ghp_")):
        api_configured = True
    elif OPENAI_API_KEY and OPENAI_API_KEY != "your_openai_api_key_here":
        api_configured = True
    
    status = {
        'vector_store_initialized': vector_store is not None,
        'chatbot_initialized': chatbot is not None,
        'api_key_configured': api_configured,
        'conversation_count': len(conversation_history)
    }
    
    if vector_store:
        db_info = vector_store.get_collection_info()
        status['document_count'] = db_info['document_count']
        status['db_status'] = db_info['status']
    else:
        status['document_count'] = 0
        status['db_status'] = 'Not initialized'
    
    return jsonify(status)

@app.route('/clear_db', methods=['POST'])
def clear_database():
    """Clear the vector database."""
    global vector_store, chatbot, conversation_history
    
    try:
        if vector_store:
            vector_store.clear_collection()
            chatbot = None
            conversation_history = []
            return jsonify({'success': True, 'message': 'Database cleared successfully'})
        else:
            return jsonify({'error': 'No database to clear'}), 400
    except Exception as e:
        return jsonify({'error': f'Error clearing database: {str(e)}'}), 500

if __name__ == '__main__':
    # Check API key
    if USE_AZURE_OPENAI:
        if not AZURE_OPENAI_API_KEY or AZURE_OPENAI_API_KEY == "your_azure_openai_api_key_here":
            print("⚠️  Warning: Azure OpenAI API key not configured!")
            print("Please set your Azure OpenAI API key in the .env file")
        else:
            print("🔵 Using Azure OpenAI")
    elif USE_GITHUB_MODELS:
        if not GITHUB_TOKEN or not (GITHUB_TOKEN.startswith("github_pat_") or GITHUB_TOKEN.startswith("ghp_")):
            print("⚠️  Warning: GitHub token not configured!")
            print("Please set your GITHUB_TOKEN in the .env file")
        else:
            print(f"🟣 Using GitHub Models ({GITHUB_MODEL})")
    else:
        if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
            print("⚠️  Warning: OpenAI API key not configured!")
            print("Please set your OpenAI API key in the .env file")
        else:
            print("🟢 Using OpenAI")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
