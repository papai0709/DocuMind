# Document Chatbot

A sophisticated document chatbot that can scan your document library and answer questions based on the content. Built with LangChain, OpenAI, and modern web frameworks.

## 🌟 Features

- 📄 **Multi-format Support**: PDF, DOCX, and TXT files
- 🧠 **Advanced AI**: Powered by Azure OpenAI or OpenAI GPT models
- 🔍 **Semantic Search**: Uses vector embeddings for accurate document retrieval
- 💬 **Dual Web Interfaces**: 
  - **Streamlit UI**: Feature-rich, interactive interface
  - **Flask UI**: Clean, responsive web interface
- 🗂️ **Document Management**: Easy document upload and indexing
- ⚡ **Fast Retrieval**: ChromaDB vector database for efficient search
- 🎯 **Source Attribution**: Shows which documents provided each answer

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Run the setup script
./setup.bat          # Windows
python setup.py      # Cross-platform
```

### Option 2: Manual Setup
1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**
   ```bash
   copy .env.example .env    # Windows
   cp .env.example .env      # Linux/Mac
   ```
   Edit `.env` and add your Azure OpenAI or OpenAI credentials:
   
   **For Azure OpenAI (Recommended)**:
   ```
   USE_AZURE_OPENAI=true
   AZURE_OPENAI_API_KEY=your_azure_openai_api_key
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_VERSION=2024-02-15-preview
   AZURE_CHAT_DEPLOYMENT_NAME=gpt-35-turbo
   AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002
   ```
   
   **For OpenAI**:
   ```
   USE_AZURE_OPENAI=false
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

3. **Launch the Application**
   ```bash
   # Option A: Use the launcher
   python launcher.py --ui streamlit
   
   # Option B: Direct launch
   streamlit run app.py                # Streamlit UI
   python flask_app.py                 # Flask UI
   
   # Option C: Windows batch file
   start.bat
   ```

## 🖥️ Web Interfaces

### Streamlit UI (Port 8501)
- **Rich Features**: Advanced chat interface with file upload
- **Interactive Sidebar**: Document management and settings
- **Real-time Updates**: Live status indicators and progress bars
- **Enhanced Chat**: Message history with source citations

### Flask UI (Port 5000)
- **Clean Design**: Bootstrap-based responsive interface
- **Drag & Drop**: Easy file upload with progress tracking
- **RESTful API**: JSON-based communication
- **Modern UI**: FontAwesome icons and smooth animations

## 📚 Supported Document Formats

| Format | Extension | Features |
|--------|-----------|----------|
| PDF | `.pdf` | Text extraction, multi-page support |
| Microsoft Word | `.docx` | Text and formatting extraction |
| Plain Text | `.txt` | Direct text processing |

## 🔧 Configuration

### Environment Variables (.env)
```bash
# Azure OpenAI (Recommended)
USE_AZURE_OPENAI=true
AZURE_OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_CHAT_DEPLOYMENT_NAME=gpt-35-turbo
AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002

# OR OpenAI (Alternative)
USE_AZURE_OPENAI=false
OPENAI_API_KEY=your_openai_api_key_here

# Optional Configuration
DEFAULT_LLM_MODEL=gpt-3.5-turbo
DEFAULT_EMBEDDING_MODEL=text-embedding-ada-002
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
CHROMA_DB_PATH=./chroma_db
```

### Model Options
- **GPT-3.5-turbo**: Fast and cost-effective (default)
- **GPT-4**: More accurate but slower
- **GPT-4-turbo**: Balanced performance

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Web Interface │    │  Document        │    │  Vector Store   │
│                 │    │  Processor       │    │  (ChromaDB)     │
│ • Streamlit     │◄──►│                  │◄──►│                 │
│ • Flask         │    │ • PDF Parser     │    │ • Embeddings    │
└─────────────────┘    │ • DOCX Parser    │    │ • Similarity    │
                       │ • Text Splitter  │    │   Search        │
                       └──────────────────┘    └─────────────────┘
                                  │
                                  ▼
                       ┌──────────────────┐
                       │    Chatbot       │
                       │                  │
                       │ • LangChain      │
                       │ • Azure OpenAI/  │
                       │   OpenAI GPT     │
                       │ • RetrievalQA    │
                       └──────────────────┘
```

## 📖 Usage Guide

### 1. Document Upload
1. Navigate to the web interface
2. Upload documents using drag-and-drop or file selector
3. Wait for processing (documents are chunked and embedded)
4. Start asking questions!

### 2. Asking Questions
- **Specific Questions**: "What is the main theme of document X?"
- **Comparative Questions**: "How do documents A and B differ?"
- **Detailed Queries**: "Explain the methodology described in the research paper"
- **Summary Requests**: "Summarize the key findings"

### 3. Managing Documents
- **Clear Chat**: Remove conversation history
- **Clear Database**: Remove all documents and start fresh
- **View Sources**: See which documents contributed to each answer

## 🛠️ Development

### Project Structure
```
document-chatbot/
├── app.py                 # Streamlit web interface
├── flask_app.py          # Flask web interface
├── config.py             # Configuration settings
├── document_processor.py # Document parsing and chunking
├── vector_store.py       # ChromaDB vector storage
├── chatbot.py            # Question-answering logic
├── launcher.py           # Launch script for both UIs
├── templates/            # Flask HTML templates
├── sample_documents/     # Example documents
├── setup.py              # Setup script
├── test_setup.py        # Test suite
└── requirements.txt      # Python dependencies
```

### Running Tests
```bash
python test_setup.py
```

### API Endpoints (Flask)
- `POST /upload` - Upload documents
- `POST /chat` - Send chat message
- `GET /status` - Get system status
- `GET /history` - Get conversation history
- `POST /clear_history` - Clear chat history
- `POST /clear_db` - Clear database

## 🚨 Troubleshooting

### Common Issues

1. **API Key Not Working**
   - Verify your Azure OpenAI or OpenAI API key is valid
   - Check for sufficient credits/quota
   - Ensure correct endpoint and deployment names (Azure OpenAI)
   - Ensure no extra spaces in .env file

2. **Import Errors**
   - Run: `pip install -r requirements.txt`
   - Try: `pip install --upgrade langchain langchain-openai`

3. **File Processing Fails**
   - Check file format (PDF, DOCX, TXT only)
   - Verify file size < 10MB
   - Ensure file is not corrupted

4. **Vector Store Issues**
   - Clear database: Use "Clear DB" button
   - Delete `chroma_db/` folder manually
   - Restart the application

## 📄 License

MIT License - see LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📞 Support

- **Documentation**: Check README.md and sample documents
- **Issues**: Create GitHub issues for bugs
- **Questions**: Use GitHub discussions

---

Built with ❤️ using LangChain, Azure OpenAI, Streamlit, and Flask.
