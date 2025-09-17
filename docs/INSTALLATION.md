# DocuMind Installation Guide 📦

## Overview

DocuMind is designed to be **zero-configuration** and **portable**. This guide covers all installation methods from simple to advanced.

## System Requirements

### Minimum Requirements
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum, 4GB recommended
- **Storage**: 500MB for installation, additional space for documents
- **Internet**: Required for initial setup and AI model access

### Supported Platforms
- ✅ **Windows**: 10, 11 (x64)
- ✅ **macOS**: 10.14+ (Intel and Apple Silicon)
- ✅ **Linux**: Ubuntu 18.04+, Debian 10+, CentOS 7+, Fedora 30+

## Installation Methods

### Method 1: One-Click Installation (Recommended)

The easiest way to get started:

#### Windows
1. Download DocuMind
2. Double-click `run_windows.bat`
3. Follow the prompts

#### Mac/Linux
1. Download DocuMind
2. Run `./run_unix.sh` in Terminal
3. Follow the prompts

#### Universal
```bash
python launch.py
```

### Method 2: Automatic Setup

For more control over the installation:

```bash
# Download DocuMind
# Navigate to the folder
# Run the automated setup
python portable_setup.py
```

**What this does:**
- ✅ Detects your operating system
- ✅ Creates isolated virtual environment
- ✅ Installs all dependencies
- ✅ Configures platform-specific optimizations
- ✅ Creates launcher shortcuts
- ✅ Runs configuration wizard

### Method 3: Git Installation

For developers and advanced users:

```bash
# Clone the repository
git clone https://github.com/papai0709/DocuMind.git
cd DocuMind

# Run setup
python portable_setup.py

# Or manual setup
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
pip install -r requirements-portable.txt
```

### Method 4: Manual Installation

Step-by-step manual installation:

1. **Create Virtual Environment**
   ```bash
   python -m venv documind_env
   ```

2. **Activate Virtual Environment**
   ```bash
   # Windows
   documind_env\Scripts\activate
   
   # Mac/Linux
   source documind_env/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   # Use platform-specific requirements
   pip install -r requirements-portable.txt
   ```

4. **Configure Environment**
   ```bash
   python easy_config.py
   ```

5. **Launch Application**
   ```bash
   python launch.py
   ```

## Platform-Specific Instructions

### Windows Installation

#### Prerequisites
1. **Install Python**
   - Download from [python.org](https://python.org)
   - ⚠️ **IMPORTANT**: Check "Add Python to PATH"
   - Verify: Open Command Prompt, type `python --version`

2. **Install Git** (optional)
   - Download from [git-scm.com](https://git-scm.com)

#### Quick Install
```cmd
# Download DocuMind
# Open Command Prompt in DocuMind folder
run_windows.bat
```

#### Advanced Install
```cmd
# Using Command Prompt
python portable_setup.py

# Using PowerShell
python.exe portable_setup.py
```

#### Troubleshooting Windows
- **Python not found**: Reinstall Python with PATH option
- **Permission errors**: Run Command Prompt as Administrator
- **Antivirus blocking**: Add DocuMind folder to antivirus exclusions

### macOS Installation

#### Prerequisites
1. **Install Python via Homebrew** (recommended)
   ```bash
   # Install Homebrew first
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   
   # Install Python
   brew install python
   ```

2. **Alternative: Python.org**
   - Download from [python.org](https://python.org)
   - Install the PKG file

#### Quick Install
```bash
# Download DocuMind
# Open Terminal in DocuMind folder
chmod +x run_unix.sh
./run_unix.sh
```

#### Advanced Install
```bash
python3 portable_setup.py
```

#### Troubleshooting macOS
- **Permission denied**: Run `chmod +x run_unix.sh`
- **Python command not found**: Use `python3` instead of `python`
- **Xcode tools**: Install with `xcode-select --install`

### Linux Installation

#### Prerequisites

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip python3-dev
```

**CentOS/RHEL/Fedora:**
```bash
# CentOS/RHEL
sudo yum install python3 python3-venv python3-pip python3-devel

# Fedora
sudo dnf install python3 python3-venv python3-pip python3-devel
```

**Arch Linux:**
```bash
sudo pacman -S python python-pip python-virtualenv
```

#### Quick Install
```bash
# Download DocuMind
# Open terminal in DocuMind folder
chmod +x run_unix.sh
./run_unix.sh
```

#### Advanced Install
```bash
python3 portable_setup.py
```

#### Troubleshooting Linux
- **Python not found**: Install python3-dev package
- **Pip not found**: Install python3-pip package
- **Permission errors**: Use `sudo` for system-wide installation
- **Virtual environment errors**: Install python3-venv package

## Dependencies and Requirements

### Core Dependencies (Automatic)
- **Streamlit**: Web interface framework
- **LangChain**: AI and document processing
- **ChromaDB**: Vector database
- **OpenAI**: AI model access
- **Azure SDK**: Azure OpenAI integration
- **PyPDF2**: PDF processing
- **python-docx**: DOCX processing

### Platform-Specific Dependencies

**Windows** (`requirements-windows.txt`):
- **pywin32**: Windows-specific functionality
- **colorama**: Colored console output

**Unix/Linux** (`requirements-unix.txt`):
- **readline**: Enhanced terminal experience
- **termcolor**: Colored output

**Portable** (`requirements-portable.txt`):
- Core dependencies that work everywhere

### Optional Dependencies
```bash
# Performance improvements
pip install watchdog psutil

# Development tools
pip install pytest black flake8

# Additional file formats
pip install python-pptx openpyxl
```

## Configuration

### Automatic Configuration
DocuMind includes several configuration tools:

1. **GUI Configuration** (easiest)
   ```bash
   python easy_config.py
   ```

2. **Command Line Configuration**
   ```bash
   python portable_setup.py
   ```

3. **Interactive Setup**
   ```bash
   python launch.py
   ```

### Manual Configuration
Create `.env` file in project root:

```env
# Azure OpenAI (Recommended)
USE_AZURE_OPENAI=true
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_CHAT_DEPLOYMENT_NAME=gpt-4
AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002

# Or OpenAI
USE_AZURE_OPENAI=false
OPENAI_API_KEY=your_openai_key_here

# Optional settings
APP_TITLE=DocuMind
CHUNK_SIZE=1000
MAX_FILE_SIZE_MB=10
```

## API Key Setup

### Azure OpenAI (Recommended)

1. **Create Azure OpenAI Resource**
   - Go to [Azure Portal](https://portal.azure.com)
   - Create new Azure OpenAI resource
   - Note the endpoint URL and keys

2. **Deploy Models**
   - Deploy a chat model (e.g., gpt-4)
   - Deploy an embedding model (e.g., text-embedding-ada-002)

3. **Configure DocuMind**
   ```bash
   python easy_config.py
   ```
   Enter your Azure details when prompted.

### OpenAI

1. **Get API Key**
   - Go to [platform.openai.com](https://platform.openai.com)
   - Create account and get API key

2. **Configure DocuMind**
   ```bash
   python easy_config.py
   ```
   Enter your OpenAI key when prompted.

## Verification

### Test Installation
```bash
# Run diagnostic tests
python tests/test_setup.py

# Check configuration
python tests/test_azure_config.py

# Verify dependencies
python verify_deps.py
```

### Expected Output
✅ All tests should pass
✅ Web interface should open
✅ Document upload should work
✅ Chat responses should be generated

## Uninstallation

### Remove DocuMind
```bash
# Remove virtual environment
rm -rf .venv

# Remove database (optional)
rm -rf data/chroma_db

# Remove configuration (optional)
rm .env
```

### Complete Cleanup
```bash
# Remove everything
rm -rf documind_folder
```

## Updating

### Update DocuMind
```bash
# If installed via Git
git pull origin main
python portable_setup.py

# If downloaded as ZIP
# Download new version and replace files
python portable_setup.py
```

### Update Dependencies
```bash
# Activate virtual environment
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Update packages
pip install -r requirements-portable.txt --upgrade
```

## Docker Installation (Advanced)

For containerized deployment:

```dockerfile
# Dockerfile included in project
docker build -t documind .
docker run -p 8501:8501 -p 5000:5000 documind
```

## Performance Optimization

### System Optimization
- **SSD Storage**: Store database on SSD for faster access
- **Memory**: Allocate 4GB+ RAM for large documents
- **CPU**: Multi-core processor recommended for processing

### Application Optimization
```env
# Performance settings in .env
ENABLE_CACHING=true
CHUNK_SIZE=1500
CHUNK_OVERLAP=150
MAX_WORKERS=4
```

## Security Considerations

### API Key Security
- ✅ API keys stored in `.env` (never committed to git)
- ✅ `.gitignore` includes `.env` file
- ✅ Local processing only

### Data Privacy
- ✅ Documents processed locally
- ✅ Vector database stored locally
- ✅ No data sent to external servers (except AI API calls)

### Network Security
- ✅ Local web interface only
- ✅ No external network access required (except AI APIs)
- ✅ Firewall friendly

## Support and Help

### Self-Help
1. Check troubleshooting section above
2. Run `python tests/test_setup.py`
3. Check logs in terminal/command prompt

### Community Support
- **GitHub Issues**: Report bugs and feature requests
- **Documentation**: Comprehensive guides in `/docs`
- **Examples**: Sample configurations and use cases

### Professional Support
For enterprise deployments, consider:
- Custom model deployments
- Integration services
- Training and consultation

---

**Next Steps**: After installation, see the [Quick Start Guide](QUICK_START_GUIDE.md) to begin using DocuMind!
