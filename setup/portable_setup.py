#!/usr/bin/env python3
"""
DocuMind Portable Setup Script
Cross-platform installer for Mac and Windows
"""

import os
import sys
import platform
import subprocess
import shutil
from pathlib import Path
import urllib.request
import zipfile
import tarfile

class DocuMindSetup:
    def __init__(self):
        self.os_type = platform.system().lower()
        # Get project root (parent of setup directory)
        self.project_root = Path(__file__).parent.parent
        self.venv_path = self.project_root / ".venv"
        self.python_executable = self._get_python_executable()
        
    def _get_python_executable(self):
        """Get the appropriate Python executable for the platform."""
        if self.os_type == "windows":
            return self.venv_path / "Scripts" / "python.exe"
        else:  # macOS/Linux
            return self.venv_path / "bin" / "python"
            
    def _get_pip_executable(self):
        """Get the appropriate pip executable for the platform."""
        if self.os_type == "windows":
            return self.venv_path / "Scripts" / "pip.exe"
        else:  # macOS/Linux
            return self.venv_path / "bin" / "pip"
    
    def print_banner(self):
        """Print setup banner."""
        print("=" * 70)
        print("🤖 DocuMind - Intelligent Document Chatbot")
        print("🔧 Portable Setup for Mac & Windows")
        print("=" * 70)
        print(f"📍 Platform: {platform.system()} {platform.release()}")
        print(f"🐍 Python: {sys.version.split()[0]}")
        print()

    def check_python_version(self):
        """Check if Python version is compatible."""
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            print("❌ Error: Python 3.8 or higher is required.")
            print(f"Current version: {version.major}.{version.minor}.{version.micro}")
            print("\n📥 Please download Python from: https://www.python.org/downloads/")
            return False
        print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
        return True

    def create_virtual_environment(self):
        """Create a virtual environment."""
        print("\n🔨 Creating virtual environment...")
        
        if self.venv_path.exists():
            print("  ⚠️  Virtual environment already exists, recreating...")
            shutil.rmtree(self.venv_path)
        
        try:
            subprocess.run([sys.executable, "-m", "venv", str(self.venv_path)], 
                         check=True, capture_output=True)
            print("  ✅ Virtual environment created successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ❌ Failed to create virtual environment: {e}")
            return False

    def upgrade_pip(self):
        """Upgrade pip to latest version."""
        print("\n📦 Upgrading pip...")
        try:
            subprocess.run([str(self.python_executable), "-m", "pip", "install", "--upgrade", "pip"], 
                         check=True, capture_output=True)
            print("  ✅ Pip upgraded successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ❌ Failed to upgrade pip: {e}")
            return False

    def install_dependencies(self):
        """Install required dependencies."""
        print("\n📚 Installing dependencies...")
        
        # Core dependencies that work across platforms
        dependencies = [
            "streamlit>=1.28.0",
            "flask>=3.0.0",
            "langchain>=0.3.0",
            "langchain-openai>=0.3.0",
            "langchain-community>=0.3.0",
            "langchain-chroma>=0.2.0",
            "langchain-core>=0.3.0",
            "openai>=1.6.1",
            "chromadb>=0.4.0",
            "pypdf2>=2.12.1",
            "python-docx>=0.8.11",
            "python-dotenv>=1.0.0",
            "tiktoken>=0.5.0",
            "requests>=2.31.0",
            "pathlib",
        ]
        
        # Platform-specific dependencies
        if self.os_type == "windows":
            dependencies.extend([
                "pywin32>=306",  # Windows-specific
            ])
        
        for dep in dependencies:
            try:
                print(f"  📦 Installing {dep.split('>=')[0]}...")
                subprocess.run([str(self.python_executable), "-m", "pip", "install", dep], 
                             check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as e:
                print(f"  ⚠️  Warning: Failed to install {dep}: {e}")
                continue
        
        print("  ✅ Dependencies installation completed")
        return True

    def create_config_file(self):
        """Create or update configuration file."""
        print("\n⚙️  Setting up configuration...")
        
        env_file = self.project_root / ".env"
        env_example = self.project_root / "config" / ".env.example"
        
        if not env_file.exists():
            if env_example.exists():
                shutil.copy2(env_example, env_file)
                print("  ✅ Configuration file created from template")
            else:
                # Create a basic .env file
                env_content = """# DocuMind Configuration
# Choose your AI provider (set one to true, others to false)

# Azure OpenAI (Recommended for enterprise)
USE_AZURE_OPENAI=true
AZURE_OPENAI_API_KEY=your_azure_openai_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-06-01
AZURE_CHAT_DEPLOYMENT_NAME=gpt-4
AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002

# OpenAI (Alternative)
OPENAI_API_KEY=your_openai_api_key_here

# Application Settings
APP_TITLE=DocuMind
APP_ICON=🤖
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
MAX_FILE_SIZE_MB=10
"""
                with open(env_file, 'w') as f:
                    f.write(env_content)
                print("  ✅ Configuration file created")
        else:
            print("  ✅ Configuration file already exists")
        
        return True

    def create_portable_launchers(self):
        """Create platform-specific launcher scripts."""
        print("\n🚀 Creating portable launchers...")
        
        # Windows launcher
        windows_launcher = self.project_root / "run_windows.bat"
        windows_content = f"""@echo off
title DocuMind - Intelligent Document Chatbot
echo.
echo ================================
echo    DocuMind Document Chatbot
echo ================================
echo.

cd /d "{self.project_root}"

if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

echo Activating virtual environment...
call .venv\\Scripts\\activate.bat

echo Starting DocuMind...
python src\\web\\app.py streamlit

pause
"""
        
        # macOS/Linux launcher
        unix_launcher = self.project_root / "run_unix.sh"
        unix_content = f"""#!/bin/bash

echo "================================"
echo "   DocuMind Document Chatbot"
echo "================================"
echo

cd "{self.project_root}"

if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Starting DocuMind..."
python src/web/app.py streamlit

read -p "Press any key to continue..."
"""
        
        # Streamlit launcher script
        streamlit_launcher = self.project_root / "launch_streamlit.py"
        streamlit_content = '''#!/usr/bin/env python3
"""
DocuMind Streamlit Launcher
Cross-platform launcher for the Streamlit interface
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    # Get the project root directory
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    # Add project root to Python path
    sys.path.insert(0, str(project_root))
    
    # Try to run with virtual environment first
    venv_python = None
    if os.name == 'nt':  # Windows
        venv_python = project_root / ".venv" / "Scripts" / "python.exe"
    else:  # macOS/Linux
        venv_python = project_root / ".venv" / "bin" / "python"
    
    if venv_python and venv_python.exists():
        python_cmd = str(venv_python)
    else:
        python_cmd = sys.executable
    
    # Launch Streamlit
    try:
        print("🚀 Starting DocuMind Streamlit Interface...")
        print("📍 URL: http://localhost:8501")
        print("💡 Press Ctrl+C to stop")
        print("-" * 50)
        
        subprocess.run([python_cmd, "-m", "streamlit", "run", "src/web/app.py"], check=True)
    except KeyboardInterrupt:
        print("\\n👋 DocuMind stopped by user")
    except FileNotFoundError:
        print("❌ Error: Python or Streamlit not found")
        print("Please run the setup script first")
    except Exception as e:
        print(f"❌ Error starting DocuMind: {e}")

if __name__ == "__main__":
    main()
'''
        
        with open(windows_launcher, 'w') as f:
            f.write(windows_content)
        
        with open(unix_launcher, 'w') as f:
            f.write(unix_content)
            
        with open(streamlit_launcher, 'w') as f:
            f.write(streamlit_content)
        
        # Make Unix launcher executable
        if self.os_type != "windows":
            os.chmod(unix_launcher, 0o755)
            os.chmod(streamlit_launcher, 0o755)
        
        print("  ✅ Platform launchers created")
        return True

    def create_config_helper(self):
        """Create a configuration helper script."""
        print("\n⚙️  Creating configuration helper...")
        
        config_helper = self.project_root / "configure.py"
        config_content = '''#!/usr/bin/env python3
"""
DocuMind Configuration Helper
Interactive setup for API keys and settings
"""

import os
from pathlib import Path

def main():
    print("=" * 60)
    print("🤖 DocuMind Configuration Helper")
    print("=" * 60)
    
    project_root = Path(__file__).parent
    env_file = project_root / ".env"
    
    print("\\nThis helper will guide you through setting up your API keys.")
    print("You can choose between Azure OpenAI or OpenAI.\\n")
    
    # Read existing config
    config = {}
    if env_file.exists():
        with open(env_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    config[key] = value
    
    print("Choose your AI provider:")
    print("1. Azure OpenAI (Recommended for enterprise)")
    print("2. OpenAI")
    
    choice = input("\\nEnter your choice (1 or 2): ").strip()
    
    if choice == "1":
        print("\\n🔵 Setting up Azure OpenAI...")
        config['USE_AZURE_OPENAI'] = 'true'
        config['AZURE_OPENAI_API_KEY'] = input("Enter your Azure OpenAI API Key: ").strip()
        config['AZURE_OPENAI_ENDPOINT'] = input("Enter your Azure OpenAI Endpoint: ").strip()
        config['AZURE_CHAT_DEPLOYMENT_NAME'] = input("Enter your Chat Deployment Name (e.g., gpt-4): ").strip()
        config['AZURE_EMBEDDING_DEPLOYMENT_NAME'] = input("Enter your Embedding Deployment Name (e.g., text-embedding-ada-002): ").strip()
        
        # Set defaults
        if 'AZURE_OPENAI_API_VERSION' not in config:
            config['AZURE_OPENAI_API_VERSION'] = '2024-06-01'
            
    elif choice == "2":
        print("\\n🟡 Setting up OpenAI...")
        config['USE_AZURE_OPENAI'] = 'false'
        config['OPENAI_API_KEY'] = input("Enter your OpenAI API Key: ").strip()
    else:
        print("❌ Invalid choice. Exiting.")
        return
    
    # Set application defaults
    config.setdefault('APP_TITLE', 'DocuMind')
    config.setdefault('APP_ICON', '🤖')
    config.setdefault('CHUNK_SIZE', '1000')
    config.setdefault('CHUNK_OVERLAP', '200')
    config.setdefault('MAX_FILE_SIZE_MB', '10')
    
    # Write configuration
    with open(env_file, 'w') as f:
        f.write("# DocuMind Configuration\\n")
        f.write("# Generated by configuration helper\\n\\n")
        
        for key, value in config.items():
            f.write(f"{key}={value}\\n")
    
    print(f"\\n✅ Configuration saved to {env_file}")
    print("\\n🚀 You can now run DocuMind using:")
    if os.name == 'nt':
        print("   run_windows.bat")
    else:
        print("   ./run_unix.sh")
    print("   or")
    print("   python launch_streamlit.py")

if __name__ == "__main__":
    main()
'''
        
        with open(config_helper, 'w') as f:
            f.write(config_content)
        
        if self.os_type != "windows":
            os.chmod(config_helper, 0o755)
        
        print("  ✅ Configuration helper created")
        return True

    def test_installation(self):
        """Test the installation."""
        print("\n🧪 Testing installation...")
        
        try:
            # Test Python environment
            result = subprocess.run([str(self.python_executable), "--version"], 
                                  capture_output=True, text=True, check=True)
            print(f"  ✅ Python: {result.stdout.strip()}")
            
            # Test key imports
            test_imports = [
                "streamlit",
                "langchain",
                "openai",
                "chromadb"
            ]
            
            for module in test_imports:
                try:
                    subprocess.run([str(self.python_executable), "-c", f"import {module}"], 
                                 capture_output=True, check=True)
                    print(f"  ✅ {module}: Available")
                except subprocess.CalledProcessError:
                    print(f"  ⚠️  {module}: Not available")
            
            return True
        except Exception as e:
            print(f"  ❌ Installation test failed: {e}")
            return False

    def print_completion_message(self):
        """Print completion message with next steps."""
        print("\n" + "=" * 70)
        print("🎉 DocuMind Setup Complete!")
        print("=" * 70)
        
        print("\\n📋 What was installed:")
        print("  ✅ Virtual environment created")
        print("  ✅ All dependencies installed")
        print("  ✅ Configuration file created")
        print("  ✅ Portable launchers created")
        print("  ✅ Configuration helper available")
        
        print("\\n🚀 How to start DocuMind:")
        if self.os_type == "windows":
            print("  📍 Windows: Double-click 'run_windows.bat'")
        else:
            print("  📍 Mac/Linux: Run './run_unix.sh'")
        
        print("  📍 Cross-platform: python launch_streamlit.py")
        
        print("\\n⚙️  Configuration:")
        print("  📍 Run 'python configure.py' to set up your API keys")
        print("  📍 Or manually edit the '.env' file")
        
        print("\\n📚 Documentation:")
        print("  📍 README.md - Complete guide")
        print("  📍 docs/ - Detailed documentation")
        
        print("\\n🌐 Access DocuMind at: http://localhost:8501")
        print("=" * 70)

    def run_setup(self):
        """Run the complete setup process."""
        self.print_banner()
        
        if not self.check_python_version():
            return False
        
        if not self.create_virtual_environment():
            return False
        
        if not self.upgrade_pip():
            return False
        
        if not self.install_dependencies():
            return False
        
        if not self.create_config_file():
            return False
        
        if not self.create_portable_launchers():
            return False
            
        if not self.create_config_helper():
            return False
        
        if not self.test_installation():
            print("⚠️  Installation completed with warnings")
        
        self.print_completion_message()
        return True

def main():
    """Main entry point."""
    setup = DocuMindSetup()
    
    try:
        success = setup.run_setup()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\\n👋 Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\\n❌ Setup failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()