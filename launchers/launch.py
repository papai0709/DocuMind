#!/usr/bin/env python3
"""
DocuMind Universal Launcher
Cross-platform launcher that works on Windows, Mac, and Linux
"""

import os
import sys
import subprocess
import platform
import time
from pathlib import Path

class DocuMindLauncher:
    def __init__(self):
        self.os_type = platform.system().lower()
        # Get project root (parent of launchers directory)
        self.project_root = Path(__file__).parent.parent
        self.venv_path = self.project_root / ".venv"
        
    def get_python_executable(self):
        """Get the appropriate Python executable for the platform."""
        if self.os_type == "windows":
            return self.venv_path / "Scripts" / "python.exe"
        else:  # macOS/Linux
            return self.venv_path / "bin" / "python"
    
    def get_system_python(self):
        """Get system Python executable."""
        if self.os_type == "windows":
            return "python"
        else:
            return "python3"
    
    def print_banner(self):
        """Print startup banner."""
        print("=" * 60)
        print("🤖 DocuMind - Intelligent Document Chatbot")
        print(f"🖥️  Platform: {platform.system()} {platform.release()}")
        print("=" * 60)
        print()
    
    def check_python(self):
        """Check if Python is available."""
        try:
            result = subprocess.run([self.get_system_python(), "--version"], 
                                  capture_output=True, text=True, check=True)
            version = result.stdout.strip()
            print(f"✅ {version}")
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("❌ Python not found!")
            print("\n📥 Please install Python:")
            if self.os_type == "windows":
                print("   Download from: https://www.python.org/downloads/")
                print("   ⚠️  Make sure to check 'Add Python to PATH'")
            elif self.os_type == "darwin":  # macOS
                print("   Using Homebrew: brew install python")
                print("   Or download from: https://www.python.org/downloads/")
            else:  # Linux
                print("   Ubuntu/Debian: sudo apt install python3 python3-venv python3-pip")
                print("   CentOS/RHEL: sudo yum install python3 python3-venv python3-pip")
            return False
    
    def setup_environment(self):
        """Set up virtual environment if needed."""
        venv_python = self.get_python_executable()
        
        if not self.venv_path.exists():
            print("🔨 Creating virtual environment...")
            try:
                subprocess.run([self.get_system_python(), "-m", "venv", str(self.venv_path)], 
                             check=True)
                print("✅ Virtual environment created")
            except subprocess.CalledProcessError:
                print("❌ Failed to create virtual environment")
                return False
        
        # Check if core packages are installed
        try:
            subprocess.run([str(venv_python), "-c", "import streamlit"], 
                         capture_output=True, check=True)
            print("✅ Dependencies available")
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("📦 Installing dependencies...")
            return self.install_dependencies()
    
    def install_dependencies(self):
        """Install required dependencies."""
        venv_python = self.get_python_executable()
        
        if not venv_python.exists():
            print("❌ Virtual environment not found")
            return False
        
        try:
            # Upgrade pip first
            subprocess.run([str(venv_python), "-m", "pip", "install", "--upgrade", "pip"], 
                         check=True, capture_output=True)
            
            # Install core dependencies
            packages = [
                "streamlit>=1.28.0",
                "flask>=3.0.0",
                "langchain>=0.3.0",
                "langchain-openai>=0.3.0",
                "langchain-community>=0.3.0",
                "langchain-chroma>=0.2.0",
                "openai>=1.6.1",
                "chromadb>=0.4.0",
                "pypdf2>=2.12.1",
                "python-docx>=0.8.11",
                "python-dotenv>=1.0.0",
                "tiktoken>=0.5.0",
                "requests>=2.31.0"
            ]
            
            for package in packages:
                print(f"   Installing {package.split('>=')[0]}...")
                subprocess.run([str(venv_python), "-m", "pip", "install", package], 
                             check=True, capture_output=True)
            
            print("✅ Dependencies installed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install dependencies: {e}")
            return False
    
    def check_configuration(self):
        """Check if configuration exists."""
        env_file = self.project_root / ".env"
        
        if not env_file.exists():
            print("⚙️ Configuration not found")
            print("\n🔧 Please configure DocuMind:")
            print("   Option 1: python easy_config.py  (GUI/CLI tool)")
            print("   Option 2: Copy .env.example to .env and edit manually")
            
            response = input("\nWould you like to run the configuration tool now? (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                try:
                    subprocess.run([str(self.get_python_executable()), "easy_config.py"], check=True)
                    return env_file.exists()
                except subprocess.CalledProcessError:
                    print("❌ Configuration tool failed")
                    return False
            else:
                return False
        
        print("✅ Configuration found")
        return True
    
    def launch_streamlit(self):
        """Launch the Streamlit application."""
        venv_python = self.get_python_executable()
        app_path = self.project_root / "src" / "web" / "app.py"
        
        if not app_path.exists():
            print(f"❌ Application not found: {app_path}")
            return False
        
        print("🚀 Starting DocuMind...")
        print("📍 URL: http://localhost:8501")
        print("💡 Press Ctrl+C to stop")
        print("-" * 60)
        
        try:
            # Change to project directory
            os.chdir(self.project_root)
            
            # Start Streamlit
            subprocess.run([str(venv_python), "-m", "streamlit", "run", str(app_path)], 
                         check=True)
        except KeyboardInterrupt:
            print("\n👋 DocuMind stopped by user")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to start DocuMind: {e}")
            return False
        except FileNotFoundError:
            print("❌ Streamlit not found. Please run setup first.")
            return False
    
    def launch_flask(self):
        """Launch the Flask application."""
        venv_python = self.get_python_executable()
        app_path = self.project_root / "src" / "web" / "flask_app.py"
        
        if not app_path.exists():
            print(f"❌ Flask application not found: {app_path}")
            return False
        
        print("🚀 Starting DocuMind (Flask)...")
        print("📍 URL: http://localhost:5000")
        print("💡 Press Ctrl+C to stop")
        print("-" * 60)
        
        try:
            # Change to project directory and set environment
            os.chdir(self.project_root)
            env = os.environ.copy()
            env['FLASK_APP'] = str(app_path)
            env['FLASK_ENV'] = 'development'
            
            # Start Flask
            subprocess.run([str(venv_python), str(app_path)], check=True, env=env)
        except KeyboardInterrupt:
            print("\n👋 DocuMind stopped by user")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to start DocuMind: {e}")
            return False
    
    def show_menu(self):
        """Show interface selection menu."""
        print("Choose interface:")
        print("1. Streamlit (Recommended)")
        print("2. Flask")
        print("3. Exit")
        
        while True:
            choice = input("\nEnter choice (1-3): ").strip()
            if choice == "1":
                return "streamlit"
            elif choice == "2":
                return "flask"
            elif choice == "3":
                return "exit"
            else:
                print("Please enter 1, 2, or 3")
    
    def run(self):
        """Main run method."""
        self.print_banner()
        
        # Check Python
        if not self.check_python():
            input("Press Enter to exit...")
            return False
        
        # Setup environment
        if not self.setup_environment():
            print("❌ Environment setup failed")
            input("Press Enter to exit...")
            return False
        
        # Check configuration
        if not self.check_configuration():
            print("❌ Configuration required")
            input("Press Enter to exit...")
            return False
        
        # Show menu and launch
        interface = self.show_menu()
        
        if interface == "streamlit":
            return self.launch_streamlit()
        elif interface == "flask":
            return self.launch_flask()
        else:
            print("👋 Goodbye!")
            return True

def main():
    """Main entry point."""
    launcher = DocuMindLauncher()
    
    try:
        success = launcher.run()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n👋 Launcher interrupted")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Launcher error: {e}")
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()