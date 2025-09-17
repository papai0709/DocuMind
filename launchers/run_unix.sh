#!/bin/bash

# DocuMind - Intelligent Document Chatbot
# macOS/Linux Portable Launcher

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}"
echo "========================================"
echo "   DocuMind - Document Chatbot"
echo "   Mac/Linux Portable Launcher"
echo "========================================"
echo -e "${NC}"

# Get the project root directory (parent of launchers)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    echo "Please install Python 3 from: https://www.python.org/downloads/"
    echo "Or use your package manager:"
    echo "  macOS: brew install python"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-venv python3-pip"
    echo "  CentOS/RHEL: sudo yum install python3 python3-venv python3-pip"
    read -p "Press any key to exit..."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.8"

if ! python3 -c "import sys; exit(0 if sys.version_info >= (3,8) else 1)"; then
    echo -e "${RED}❌ Python 3.8 or higher is required${NC}"
    echo "Current version: $PYTHON_VERSION"
    echo "Please upgrade Python"
    read -p "Press any key to exit..."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo -e "${BLUE}🔨 Creating virtual environment...${NC}"
    python3 -m venv .venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Failed to create virtual environment${NC}"
        read -p "Press any key to exit..."
        exit 1
    fi
fi

# Activate virtual environment
echo -e "${BLUE}🔄 Activating virtual environment...${NC}"
source .venv/bin/activate

# Check if requirements are installed
echo -e "${BLUE}📦 Checking dependencies...${NC}"
if ! python -c "import streamlit" &> /dev/null; then
    echo -e "${YELLOW}📚 Installing dependencies...${NC}"
    python -m pip install --upgrade pip
    python -m pip install streamlit flask langchain langchain-openai langchain-community langchain-chroma openai chromadb pypdf2 python-docx python-dotenv tiktoken requests
    
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Failed to install dependencies${NC}"
        read -p "Press any key to exit..."
        exit 1
    fi
fi

# Check if configuration exists
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚙️ No configuration found${NC}"
    echo "Please run the configuration tool first:"
    echo "  python easy_config.py"
    echo
    read -p "Would you like to configure now? (y/n): " config_choice
    if [[ $config_choice =~ ^[Yy]$ ]]; then
        python easy_config.py
    else
        echo "Please configure DocuMind before running"
        read -p "Press any key to exit..."
        exit 1
    fi
fi

# Start DocuMind
echo
echo -e "${GREEN}🚀 Starting DocuMind...${NC}"
echo -e "${GREEN}📍 URL: http://localhost:8501${NC}"
echo -e "${GREEN}💡 Press Ctrl+C to stop${NC}"
echo "========================================"
echo

# Trap Ctrl+C to gracefully exit
trap 'echo -e "\n${YELLOW}👋 DocuMind stopped${NC}"; exit 0' INT

python -m streamlit run src/web/app.py

if [ $? -ne 0 ]; then
    echo
    echo -e "${RED}❌ Failed to start DocuMind${NC}"
    echo "Please check the error messages above"
    read -p "Press any key to exit..."
fi

echo
echo -e "${YELLOW}👋 DocuMind stopped${NC}"
read -p "Press any key to exit..."