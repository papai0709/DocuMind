# DocuMind Project Structure & Technical Documentation 🏗️

## Project Architecture

DocuMind follows a **modular, portable architecture** designed for easy maintenance, cross-platform compatibility, and extensibility.

```
DocuMind/
├── 🚀 Launch & Setup
│   ├── launch.py                   # Universal launcher (all platforms)
│   ├── run_windows.bat            # Windows batch launcher
│   ├── run_unix.sh               # Mac/Linux shell launcher
│   ├── portable_setup.py          # Comprehensive installer
│   └── easy_config.py            # GUI/CLI configuration tool
│
├── 📦 Requirements Management
│   ├── requirements-portable.txt  # Core cross-platform dependencies
│   ├── requirements-windows.txt   # Windows-optimized packages
│   ├── requirements-unix.txt      # Mac/Linux-optimized packages
│   ├── requirements.txt          # Complete feature set
│   └── requirements-minimal.txt   # Lightweight core
│
├── 🧠 Core Application
│   └── src/
│       ├── core/                  # Business logic layer
│       │   ├── __init__.py
│       │   ├── chatbot.py         # AI conversation engine
│       │   ├── config.py          # Configuration management
│       │   ├── document_processor.py  # Document parsing & chunking
│       │   └── vector_store.py    # Vector database operations
│       │
│       └── web/                   # Presentation layer
│           ├── __init__.py
│           ├── app.py             # Streamlit web interface
│           ├── flask_app.py       # Flask REST API
│           └── templates/         # HTML templates
│               └── index.html
│
├── 🧪 Testing & Quality
│   └── tests/
│       ├── test_*.py             # Comprehensive test suite
│       ├── simple_test.py        # Basic functionality tests
│       └── final_test.py         # End-to-end validation
│
├── 📚 Documentation
│   └── docs/
│       ├── INSTALLATION.md       # Complete setup guide
│       ├── QUICK_START_GUIDE.md  # 5-minute getting started
│       ├── PROJECT_SUMMARY.md    # Technical overview
│       └── ARCHITECTURE.md       # This file
│
├── 🗃️ Data & Storage
│   └── data/
│       ├── uploads/              # User document uploads
│       ├── chroma_db/           # Vector database storage
│       └── sample_documents/     # Example files
│
├── 🔧 Configuration
│   ├── .env                     # Environment variables (user created)
│   ├── .gitignore              # Git exclusions
│   └── .streamlit/             # Streamlit configuration
│
└── 📄 Project Metadata
    ├── README.md               # Main project documentation
    ├── LICENSE                 # MIT license
    └── CHANGELOG.md           # Version history
```

## Core Components

### 1. Launcher System (`launch.py`, `run_*.bat/sh`)

**Purpose**: Unified cross-platform application startup
- **Universal Launcher**: `launch.py` works on all platforms
- **Platform Launchers**: Native scripts for optimal UX
- **Auto-Detection**: Identifies OS and uses appropriate methods
- **Environment Management**: Handles virtual environments automatically

**Key Features**:
- Virtual environment detection and activation
- Dependency validation
- Port conflict resolution
- Error handling with user-friendly messages
- Background process management

### 2. Setup System (`portable_setup.py`, `easy_config.py`)

**Purpose**: Zero-configuration installation and setup
- **Portable Setup**: Complete environment creation and dependency management
- **Easy Config**: GUI/CLI configuration interface
- **OS Detection**: Platform-specific optimizations
- **API Key Management**: Secure credential handling

**Key Features**:
```python
class DocuMindSetup:
    def __init__(self):
        self.os_type = self.detect_os()
        self.python_executable = self.find_python()
        self.venv_path = self.setup_virtual_environment()
    
    def detect_os(self):
        # Windows, Darwin (macOS), Linux detection
    
    def setup_virtual_environment(self):
        # Cross-platform venv creation
    
    def install_dependencies(self):
        # Platform-specific package installation
```

### 3. Core Engine (`src/core/`)

#### Configuration System (`config.py`)
**Purpose**: Centralized settings management
```python
class Config:
    def __init__(self):
        self.use_azure_openai = os.getenv('USE_AZURE_OPENAI', 'false').lower() == 'true'
        self.api_key = self.get_api_key()
        self.chunk_size = int(os.getenv('CHUNK_SIZE', 1000))
        self.max_file_size = int(os.getenv('MAX_FILE_SIZE_MB', 10))
```

#### Document Processing (`document_processor.py`)
**Purpose**: Multi-format document parsing and preparation
- **Supported Formats**: PDF, DOCX, TXT
- **Text Extraction**: Content parsing with metadata preservation
- **Chunking Strategy**: Intelligent text segmentation
- **Error Handling**: Graceful failure with user feedback

**Processing Pipeline**:
1. File type detection
2. Content extraction
3. Text normalization
4. Chunk generation with overlap
5. Metadata enrichment

#### Vector Store (`vector_store.py`)
**Purpose**: Semantic search and document retrieval
- **Vector Database**: ChromaDB for local storage
- **Embeddings**: OpenAI/Azure OpenAI text-embedding models
- **Search**: Similarity-based document retrieval
- **Persistence**: Local data storage

**Search Flow**:
```python
def search(self, query: str, k: int = 5):
    query_embedding = self.embedding_function(query)
    results = self.collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        include=['documents', 'metadatas', 'distances']
    )
    return self.format_results(results)
```

#### Chatbot Engine (`chatbot.py`)
**Purpose**: AI conversation management and response generation
- **LLM Integration**: OpenAI/Azure OpenAI models
- **Context Management**: Conversation history and document context
- **Response Generation**: Contextual answers with source citations
- **Memory**: Session-based conversation persistence

### 4. Web Interfaces (`src/web/`)

#### Streamlit Interface (`app.py`)
**Purpose**: Rich interactive web UI
- **Modern UI**: Clean, responsive design
- **Real-time Chat**: Interactive conversation interface
- **Document Management**: Upload, view, delete documents
- **Configuration**: In-app settings management

**Features**:
- File upload with drag-and-drop
- Chat history with timestamps
- Source citation display
- Progress indicators
- Error handling with user guidance

#### Flask API (`flask_app.py`)
**Purpose**: RESTful API for programmatic access
- **REST Endpoints**: Standard HTTP API
- **JSON Responses**: Structured data format
- **Integration Ready**: Easy to integrate with other systems
- **Concurrent Handling**: Multi-request support

**API Endpoints**:
```python
@app.route('/api/upload', methods=['POST'])
def upload_document():
    # Document upload and processing

@app.route('/api/chat', methods=['POST'])
def chat():
    # AI conversation endpoint

@app.route('/api/documents', methods=['GET'])
def list_documents():
    # Document management
```

## Technical Specifications

### Dependencies Architecture

#### Core Dependencies (All Platforms)
```
streamlit==1.32.0          # Web framework
langchain==0.1.10          # AI framework
chromadb==0.4.24          # Vector database
openai>=1.0.0             # AI models
python-dotenv==1.0.1      # Configuration
```

#### Platform-Specific Optimizations
```python
# Windows (requirements-windows.txt)
pywin32                   # Windows integration
colorama                  # Console colors

# Unix/Linux (requirements-unix.txt)
readline                  # Terminal enhancement
termcolor                 # Colored output
```

### Configuration Management

#### Environment Variables
```env
# AI Provider Configuration
USE_AZURE_OPENAI=true
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_CHAT_DEPLOYMENT_NAME=gpt-4
AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002

# Application Settings
APP_TITLE=DocuMind
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
MAX_FILE_SIZE_MB=10

# Performance Settings
ENABLE_CACHING=true
LOG_LEVEL=INFO
MAX_WORKERS=4
```

#### Configuration Validation
```python
def validate_config(self):
    required_fields = ['api_key', 'endpoint'] if self.use_azure else ['api_key']
    missing = [field for field in required_fields if not getattr(self, field)]
    if missing:
        raise ConfigurationError(f"Missing required fields: {missing}")
```

### Data Flow Architecture

```
User Input → Document Upload → Text Extraction → Chunking → Vector Embedding → ChromaDB Storage
     ↓
User Query → Query Embedding → Similarity Search → Context Retrieval → LLM Processing → Response
```

### Security Architecture

#### API Key Protection
- **Local Storage**: Keys stored in `.env` file only
- **Git Exclusion**: `.env` automatically ignored
- **No Transmission**: Keys never logged or transmitted
- **Environment Isolation**: Virtual environment containment

#### Data Privacy
- **Local Processing**: All documents processed locally
- **No Cloud Storage**: Documents never leave user's machine
- **Minimal API Calls**: Only query text sent to AI APIs
- **User Control**: Complete data ownership

### Performance Optimization

#### Memory Management
```python
class DocumentProcessor:
    def __init__(self, max_chunk_size=1000):
        self.max_chunk_size = max_chunk_size
        self.chunk_overlap = 200
        
    def process_large_file(self, file_path):
        # Stream processing for large files
        for chunk in self.read_chunks(file_path):
            yield self.process_chunk(chunk)
```

#### Caching Strategy
- **Embedding Cache**: Avoid recomputing embeddings
- **Response Cache**: Cache frequent queries
- **Session State**: Maintain conversation context
- **Database Indexing**: Optimized vector search

### Extension Points

#### Custom Document Processors
```python
class CustomProcessor(BaseProcessor):
    def extract_text(self, file_path: str) -> str:
        # Custom extraction logic
        pass
    
    def get_metadata(self, file_path: str) -> dict:
        # Custom metadata extraction
        pass
```

#### Custom AI Models
```python
class CustomLLM(BaseLLM):
    def generate_response(self, query: str, context: List[str]) -> str:
        # Custom model integration
        pass
```

#### Plugin Architecture
```python
class PluginManager:
    def __init__(self):
        self.plugins = {}
    
    def register_plugin(self, name: str, plugin: BasePlugin):
        self.plugins[name] = plugin
    
    def execute_plugin(self, name: str, *args, **kwargs):
        return self.plugins[name].execute(*args, **kwargs)
```

## Deployment Patterns

### Local Development
```bash
python portable_setup.py
python launch.py
```

### Production Deployment
```bash
# Docker
docker build -t documind .
docker run -p 8501:8501 documind

# Systemd Service
sudo systemctl enable documind
sudo systemctl start documind
```

### Cloud Deployment
```yaml
# Kubernetes
apiVersion: apps/v1
kind: Deployment
metadata:
  name: documind
spec:
  replicas: 3
  selector:
    matchLabels:
      app: documind
  template:
    metadata:
      labels:
        app: documind
    spec:
      containers:
      - name: documind
        image: documind:latest
        ports:
        - containerPort: 8501
```

## Monitoring & Observability

### Logging Strategy
```python
import logging

class DocuMindLogger:
    def __init__(self):
        self.logger = logging.getLogger('documind')
        self.setup_handlers()
    
    def setup_handlers(self):
        # Console and file handlers
        # Structured logging for production
```

### Health Checks
```python
@app.route('/health')
def health_check():
    return {
        'status': 'healthy',
        'database': check_database(),
        'ai_service': check_ai_service(),
        'timestamp': datetime.utcnow().isoformat()
    }
```

### Metrics Collection
- **Response Times**: API and AI model latency
- **Document Processing**: Upload and indexing times
- **Error Rates**: Failed requests and processing errors
- **Resource Usage**: Memory and CPU utilization

## Future Architecture Considerations

### Scalability
- **Horizontal Scaling**: Multi-instance deployment
- **Database Sharding**: Partition vector database
- **Caching Layer**: Redis/Memcached integration
- **Load Balancing**: Distribute requests

### Advanced Features
- **Multi-tenancy**: User isolation and data separation
- **Real-time Collaboration**: Shared document spaces
- **Advanced Search**: Hybrid search with filters
- **Custom Models**: Fine-tuned domain-specific models

### Integration Patterns
- **Webhook Support**: External system notifications
- **API Gateway**: Centralized API management
- **SSO Integration**: Enterprise authentication
- **Audit Logging**: Compliance and tracking

---

This architecture provides a solid foundation for a production-ready, scalable document intelligence system while maintaining simplicity and ease of use for end users.