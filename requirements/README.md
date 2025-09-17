# DocuMind Requirements 📦

This directory contains all dependency management files for different platforms and use cases.

## Files

### Core Requirements
- **`requirements.txt`** - Complete feature set with all dependencies
- **`requirements-minimal.txt`** - Lightweight version with core features only

### Platform-Specific Requirements
- **`requirements-portable.txt`** - Cross-platform core dependencies
- **`requirements-windows.txt`** - Windows-optimized packages with platform-specific enhancements
- **`requirements-unix.txt`** - macOS and Linux optimized packages

## Usage

### Recommended Installation
```bash
# Cross-platform compatibility (recommended)
pip install -r requirements/requirements-portable.txt

# Full feature set
pip install -r requirements/requirements.txt

# Minimal installation (lightweight)
pip install -r requirements/requirements-minimal.txt
```

### Platform-Specific Installation
```bash
# Windows
pip install -r requirements/requirements-windows.txt

# macOS/Linux
pip install -r requirements/requirements-unix.txt
```

## Dependency Categories

### Core Framework
```
streamlit>=1.28.0          # Main web interface
flask>=3.0.0               # Alternative web interface  
werkzeug>=3.0.0            # Flask web server
```

### AI & Machine Learning
```
langchain>=0.3.0           # LLM application framework
langchain-openai>=0.3.0    # OpenAI integration
langchain-community>=0.3.0 # Community loaders
langchain-chroma>=0.2.0    # ChromaDB integration
openai>=1.6.1              # OpenAI API client
tiktoken>=0.5.0            # Tokenization
```

### Vector Database & Search
```
chromadb>=0.4.0            # Vector database
faiss-cpu>=1.7.4           # Alternative vector search
sentence-transformers>=2.2.0 # Embedding models
```

### Document Processing
```
pypdf2>=2.12.1             # PDF processing
python-docx>=0.8.11        # Word documents
python-dotenv>=1.0.0       # Environment variables
```

### Web & HTTP
```
requests>=2.31.0           # HTTP client
httpx>=0.25.0              # Async HTTP client
aiohttp>=3.9.0             # Async HTTP server
uvicorn>=0.24.0            # ASGI server
```

### Platform-Specific Dependencies

#### Windows (`requirements-windows.txt`)
```
pywin32>=306               # Windows API integration
colorama>=0.4.6            # Colored console output
win32-setctime>=1.1.0      # File timestamp management
```

#### Unix/Linux (`requirements-unix.txt`)
```
readline>=6.2.4.1          # Enhanced terminal input
termcolor>=2.3.0           # Colored terminal output
psutil>=5.9.0              # System utilities
```

## Installation Strategies

### Virtual Environment (Recommended)
```bash
# Create isolated environment
python -m venv .venv

# Activate environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements/requirements-portable.txt
```

### System-Wide Installation
```bash
# Install globally (not recommended)
pip install -r requirements/requirements-portable.txt
```

### Development Installation
```bash
# Install with development tools
pip install -r requirements/requirements.txt
pip install -r requirements/requirements-dev.txt  # If available
```

## Performance Considerations

### Memory Usage
- **Minimal**: ~500MB RAM
- **Portable**: ~1GB RAM  
- **Full**: ~2GB RAM

### Disk Space
- **Minimal**: ~200MB
- **Portable**: ~500MB
- **Full**: ~1GB

### Installation Time
- **Minimal**: ~2 minutes
- **Portable**: ~5 minutes
- **Full**: ~10 minutes

## Compatibility Matrix

| Python Version | Windows | macOS | Linux | Notes |
|----------------|---------|-------|-------|-------|
| 3.8 | ✅ | ✅ | ✅ | Minimum supported |
| 3.9 | ✅ | ✅ | ✅ | Recommended |
| 3.10 | ✅ | ✅ | ✅ | Recommended |
| 3.11 | ✅ | ✅ | ✅ | Latest tested |
| 3.12 | ⚠️ | ⚠️ | ⚠️ | Some packages may not be available |

## Troubleshooting

### Common Installation Issues

#### Package Conflicts
```bash
# Clear pip cache
pip cache purge

# Force reinstall
pip install --force-reinstall -r requirements/requirements-portable.txt
```

#### Compilation Errors
```bash
# Windows: Install Visual Studio Build Tools
# macOS: xcode-select --install
# Linux: sudo apt install python3-dev build-essential
```

#### Memory Issues During Installation
```bash
# Install packages one by one
pip install streamlit
pip install langchain
# ... etc
```

#### Network/Proxy Issues
```bash
# Configure proxy
pip install --proxy http://proxy.company.com:8080 -r requirements/requirements-portable.txt

# Use trusted hosts
pip install --trusted-host pypi.org --trusted-host pypi.python.org -r requirements/requirements-portable.txt
```

### Version Management

#### Pin Versions for Production
```bash
# Generate exact versions
pip freeze > requirements/requirements-locked.txt

# Install exact versions
pip install -r requirements/requirements-locked.txt
```

#### Update Dependencies
```bash
# Update all packages
pip install --upgrade -r requirements/requirements-portable.txt

# Update specific package
pip install --upgrade streamlit
```

## Custom Requirements

### Creating Custom Requirements File
```bash
# Start with base
cp requirements/requirements-portable.txt requirements/requirements-custom.txt

# Add your packages
echo "your-package>=1.0.0" >> requirements/requirements-custom.txt

# Install
pip install -r requirements/requirements-custom.txt
```

### Enterprise Requirements
For enterprise environments, consider:
- Pinned versions for stability
- Security scanning of dependencies
- Private package repositories
- Compliance with corporate policies

## Maintenance

### Regular Updates
- Review dependencies monthly
- Test updates in development environment
- Monitor security advisories
- Update documentation when changing requirements

### Security
- Use `pip audit` to check for vulnerabilities
- Keep dependencies up to date
- Monitor security bulletins
- Consider using dependency scanning tools