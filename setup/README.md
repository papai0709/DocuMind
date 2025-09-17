# DocuMind Setup Tools 🔧

This directory contains installation and configuration tools for DocuMind.

## Files

### Setup Scripts
- **`portable_setup.py`** - Comprehensive cross-platform installer and environment manager
- **`easy_config.py`** - User-friendly GUI and CLI configuration tool for API keys

## Usage

### Complete Setup (Recommended)
```bash
# Run the portable setup from project root
python setup/portable_setup.py
```

**What it does:**
- ✅ Detects your operating system
- ✅ Creates isolated virtual environment
- ✅ Installs all required dependencies
- ✅ Configures platform-specific optimizations
- ✅ Runs configuration wizard
- ✅ Tests installation
- ✅ Provides troubleshooting guidance

### Configuration Only
```bash
# Configure API keys and settings
python setup/easy_config.py
```

**Features:**
- 🖥️ **GUI Interface** - Easy point-and-click configuration
- 💻 **CLI Interface** - Command-line for headless systems
- 🔐 **Secure Storage** - API keys stored safely in .env file
- ✅ **Validation** - Automatic validation of API keys and endpoints
- 🔄 **Easy Updates** - Change settings anytime

## Setup Process

### Automatic Installation
1. **Environment Detection** - Identifies OS and Python version
2. **Virtual Environment** - Creates isolated Python environment
3. **Dependencies** - Installs all required packages
4. **Configuration** - Guides through API key setup
5. **Testing** - Verifies everything works correctly
6. **Launch** - Optionally starts DocuMind

### Configuration Options

#### Azure OpenAI (Recommended)
```env
USE_AZURE_OPENAI=true
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_CHAT_DEPLOYMENT_NAME=gpt-4
AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002
```

#### OpenAI
```env
USE_AZURE_OPENAI=false
OPENAI_API_KEY=your_openai_key_here
```

## Dependencies Installed

### Core Dependencies
- **Streamlit** - Web interface framework
- **LangChain** - AI and document processing framework
- **ChromaDB** - Vector database for document search
- **OpenAI** - AI model integration
- **Azure SDK** - Azure OpenAI integration

### Platform-Specific
- **Windows**: pywin32, colorama for enhanced console experience
- **Unix/Linux**: readline, termcolor for better terminal interaction

### Document Processing
- **PyPDF2** - PDF document processing
- **python-docx** - Microsoft Word document processing
- **python-dotenv** - Environment variable management

## Configuration Management

### GUI Configuration
The `easy_config.py` provides a user-friendly graphical interface:
- Dropdown selection for AI provider
- Secure input fields for API keys
- Real-time validation
- Save and test functionality

### CLI Configuration  
Command-line interface for automated setups:
- Interactive prompts
- Validation and error checking
- Batch configuration support
- Headless server compatibility

## Troubleshooting

### Common Issues

#### Python Not Found
```bash
# Make sure Python is in PATH
python --version

# Install Python if needed
# Windows: Download from python.org
# Mac: brew install python
# Linux: sudo apt install python3
```

#### Permission Errors
```bash
# Windows: Run as Administrator
# Mac/Linux: Check file permissions
chmod +x setup/portable_setup.py
```

#### Network Issues
- Check internet connection
- Verify firewall settings
- Use corporate proxy if needed

#### Dependency Conflicts
```bash
# Clean installation
rm -rf .venv
python setup/portable_setup.py
```

## Advanced Configuration

### Environment Variables
```env
# Application Settings
APP_TITLE=DocuMind
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
MAX_FILE_SIZE_MB=10

# Performance Settings
ENABLE_CACHING=true
LOG_LEVEL=INFO
MAX_WORKERS=4

# Security Settings
SECURE_MODE=true
RATE_LIMIT=100
```

### Custom Installation
```python
# Programmatic setup
from setup.portable_setup import DocuMindSetup

setup = DocuMindSetup()
setup.create_virtual_environment()
setup.install_dependencies()
setup.create_config_file()
setup.test_installation()
```

## Support

### Getting Help
1. Run diagnostic: `python setup/portable_setup.py --test-only`
2. Check logs in console output
3. Verify API keys in configuration
4. Review troubleshooting guide in documentation

### Professional Support
For enterprise deployments:
- Custom installation scripts
- Automated configuration management
- Integration with existing systems
- Training and documentation