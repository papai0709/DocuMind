# Document Chatbot - Installation Guide

## 📦 Requirements

The Document Chatbot has comprehensive requirements to support all features. We provide two installation options:

### Option 1: Full Installation (Recommended)
Includes all features and both web interfaces:
```bash
pip install -r requirements.txt
```

### Option 2: Minimal Installation
Core functionality only (Streamlit UI + basic features):
```bash
pip install -r requirements-minimal.txt
```

## 📋 Dependency Categories

### Core Framework Dependencies
- **streamlit**: Main web interface
- **flask**: Alternative web interface
- **werkzeug**: Flask web server
- **itsdangerous**: Flask security

### LangChain and AI Dependencies
- **langchain**: Core framework for LLM applications
- **langchain-openai**: OpenAI integration
- **langchain-community**: Community document loaders
- **langchain-chroma**: ChromaDB integration
- **langchain-core**: Core abstractions
- **langchain-text-splitters**: Text chunking utilities

### OpenAI and AI Models
- **openai**: Official OpenAI Python client
- **tiktoken**: Tokenization for OpenAI models
- **sentence-transformers**: Embedding models
- **transformers**: Hugging Face transformers
- **torch**: PyTorch for ML models
- **huggingface-hub**: Model repository access

### Vector Database
- **chromadb**: Primary vector database
- **faiss-cpu**: Alternative vector search (CPU version)

### Document Processing
- **pypdf2**: PDF text extraction
- **python-docx**: Word document processing
- **python-dotenv**: Environment variable management

### Web Framework Dependencies
- **streamlit-chat**: Enhanced chat interface
- **requests**: HTTP client library
- **pandas**: Data manipulation
- **numpy**: Numerical computations
- **pillow**: Image processing

### HTTP and API
- **httpx**: Async HTTP client
- **aiohttp**: Async HTTP server/client
- **uvicorn**: ASGI server

### Database and Storage
- **sqlalchemy**: Database ORM
- **pydantic**: Data validation
- **pydantic-settings**: Settings management

### Utilities
- **rich**: Terminal formatting
- **typer**: CLI framework
- **tenacity**: Retry utilities
- **packaging**: Version handling
- **typing-extensions**: Type hints
- **jsonschema**: JSON validation
- **pyyaml**: YAML processing

### Development and Testing
- **build**: Package building
- **coloredlogs**: Colored logging

## 🔧 Installation Troubleshooting

### Common Issues

1. **Version Conflicts**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

2. **PyTorch Installation (if needed)**
   ```bash
   # For CPU-only (lighter)
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
   
   # For GPU support (if you have CUDA)
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

3. **Windows-specific Issues**
   - Install Microsoft C++ Build Tools if you get compilation errors
   - Use `pip install --only-binary=all` to avoid compilation

4. **Memory Issues**
   - Use minimal requirements for lower memory usage
   - Consider using CPU-only versions of ML libraries

## 📊 System Requirements

### Minimum Requirements
- **Python**: 3.8+
- **RAM**: 4GB
- **Disk**: 2GB free space
- **Internet**: Required for model downloads

### Recommended Requirements
- **Python**: 3.10+
- **RAM**: 8GB+
- **Disk**: 5GB free space
- **CPU**: 4+ cores for better performance

## 🚀 Quick Start After Installation

1. **Set up environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key
   ```

2. **Test installation**:
   ```bash
   python test_setup.py
   ```

3. **Launch application**:
   ```bash
   python launcher.py --ui streamlit
   ```

For more detailed instructions, see the main README.md file.
