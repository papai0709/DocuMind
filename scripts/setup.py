#!/usr/bin/env python3
"""
Setup script for Document Chatbot
This script helps users set up the environment and dependencies.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def print_banner():
    """Print setup banner."""
    print("=" * 60)
    print("🤖 Document Chatbot Setup")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required.")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    try:
        # Change to parent directory where requirements.txt is located
        os.chdir(os.path.join(os.path.dirname(__file__), '..'))
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements/requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error installing dependencies. Please check your internet connection.")
        return False

def setup_environment():
    """Set up environment file."""
    # Change to parent directory
    project_root = os.path.join(os.path.dirname(__file__), '..')
    os.chdir(project_root)
    
    env_example = Path("config/.env.example")
    env_file = Path(".env")
    
    if not env_example.exists():
        print("❌ Error: .env.example file not found.")
        return False
    
    if env_file.exists():
        overwrite = input("\n⚠️  .env file already exists. Overwrite? (y/N): ")
        if overwrite.lower() != 'y':
            print("✅ Keeping existing .env file.")
            return True
    
    # Copy .env.example to .env
    shutil.copy(env_example, env_file)
    print("✅ Created .env file from template.")
    
    # Prompt for OpenAI API key
    print("\n🔑 API Key Setup")
    print("You need an OpenAI API key to use this chatbot.")
    print("Get your API key from: https://platform.openai.com/api-keys")
    
    api_key = input("\nEnter your OpenAI API key (or press Enter to skip): ").strip()
    
    if api_key:
        # Update .env file with the API key
        with open(env_file, 'r') as f:
            content = f.read()
        
        content = content.replace("your_openai_api_key_here", api_key)
        
        with open(env_file, 'w') as f:
            f.write(content)
        
        print("✅ API key saved to .env file.")
    else:
        print("⚠️  Skipped API key setup. You'll need to edit .env manually.")
    
    return True

def create_directories():
    """Create necessary directories."""
    print("\n📁 Creating directories...")
    
    directories = [
        "chroma_db",
        "temp"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    print("✅ Directories created.")

def run_tests():
    """Run basic tests to verify setup."""
    print("\n🧪 Running dependency verification...")
    
    try:
        # Run the verification script from tests directory
        result = subprocess.run([sys.executable, "tests/verify_deps.py"], 
                              capture_output=True, text=True, check=False)
        
        if result.returncode == 0:
            print("✅ All dependencies verified successfully.")
            return True
        else:
            print("❌ Some dependencies are missing.")
            print("Output:", result.stdout)
            if result.stderr:
                print("Errors:", result.stderr)
            return False
    except Exception as e:
        print(f"❌ Verification failed: {e}")
        return False

def print_next_steps():
    """Print next steps for the user."""
    print("\n" + "=" * 60)
    print("🎉 Setup Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Make sure your OpenAI API key is set in the .env file")
    print("2. Run the application:")
    print("   - Streamlit: streamlit run src/web/app.py")
    print("   - Flask: python src/web/flask_app.py") 
    print("   - Or use launcher: python scripts/launcher.py")
    print("3. Upload some documents and start chatting!")
    print("\nFor help, see README.md or docs/ folder.")
    print("=" * 60)

def main():
    """Main setup function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Set up environment
    if not setup_environment():
        return False
    
    # Create directories
    create_directories()
    
    # Run tests
    if not run_tests():
        print("\n⚠️  Some tests failed. The setup might not be complete.")
        return False
    
    # Print next steps
    print_next_steps()
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
