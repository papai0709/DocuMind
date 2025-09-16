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

### Option 1: Using the Launcher (Recommended)
```bash
# Run the launcher from the project root
python scripts/launcher.py --ui streamlit

# Or for Flask interface
python scripts/launcher.py --ui flask

# Or to run both interfaces
python scripts/launcher.py --ui both
```

### Option 2: Automated Setup
```bash
# Run the setup script
python scripts/setup.py
```

### Option 3: Manual Setup
1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**
   Create a `.env` file in the project root and add your API credentials:
   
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
   OPENAI_API_KEY=your_openai_api_key
   ```

3. **Start the Application**
   ```bash
   # For Streamlit interface
   streamlit run src/web/app.py
   
   # For Flask interface
   python src/web/flask_app.py
   ```

## 📁 Project Structure

```
document-chatbot/
├── src/                     # Source code
│   ├── core/               # Core functionality
│   │   ├── chatbot.py      # Main chatbot logic
│   │   ├── config.py       # Configuration settings
│   │   ├── document_processor.py  # Document processing
│   │   └── vector_store.py # Vector database operations
│   └── web/                # Web interfaces
│       ├── app.py          # Streamlit application
│       ├── flask_app.py    # Flask application
│       └── templates/      # HTML templates
├── tests/                  # Test suite
├── scripts/                # Setup and utility scripts
│   ├── launcher.py         # Application launcher
│   └── setup.py           # Setup script
├── docs/                   # Documentation
├── data/                   # Data storage
│   ├── uploads/           # Uploaded documents
│   ├── chroma_db/         # Vector database
│   └── sample_documents/  # Sample files
├── requirements.txt        # Python dependencies
└── .env                   # Environment variables (create this)
```

## 🧪 Testing

Run the comprehensive test suite:
```bash
python tests/test_setup.py
```

## 📖 Documentation

For detailed installation and usage instructions, see the documentation in the `docs/` folder:
- [Installation Guide](docs/INSTALLATION.md)
- [Project Summary](docs/PROJECT_SUMMARY.md)

## ⚙️ Configuration

The application supports extensive configuration through environment variables. See `src/core/config.py` for all available options.

## 🤝 Contributing

This project follows a clean, organized structure:
- Core business logic is in `src/core/`
- Web interfaces are in `src/web/`
- Tests are in `tests/`
- Documentation is in `docs/`
- Data files are in `data/`

## 🛠️ Requirements

- Python 3.8+
- Required packages listed in `requirements.txt`
- Azure OpenAI or OpenAI API access

---

**Quick tip**: Use `python scripts/launcher.py --check-only` to verify your configuration before starting the application.# DocuMind
