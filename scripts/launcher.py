#!/usr/bin/env python3
"""
Launch script for Document Chatbot
Provides options to launch either Streamlit or Flask web interface.
"""

import os
import sys
import subprocess
import argparse

# Add parent directory to Python path to import from src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.core.config import (
    USE_AZURE_OPENAI,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    OPENAI_API_KEY
)

def check_api_key():
    """Check if API key is configured."""
    if USE_AZURE_OPENAI:
        if not AZURE_OPENAI_API_KEY or AZURE_OPENAI_API_KEY == "your_azure_openai_api_key_here":
            print("⚠️  Warning: Azure OpenAI API key not configured!")
            print("Please set your Azure OpenAI configuration in the .env file before starting the chatbot.")
            print("Required variables:")
            print("- AZURE_OPENAI_API_KEY")
            print("- AZURE_OPENAI_ENDPOINT") 
            print("- AZURE_OPENAI_DEPLOYMENT_NAME")
            return False
        if not AZURE_OPENAI_ENDPOINT or AZURE_OPENAI_ENDPOINT == "https://your-resource-name.openai.azure.com/":
            print("⚠️  Warning: Azure OpenAI endpoint not configured!")
            print("Please set AZURE_OPENAI_ENDPOINT in the .env file.")
            return False
        print("🔵 Using Azure OpenAI")
        return True
    else:
        if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
            print("⚠️  Warning: OpenAI API key not configured!")
            print("Please set your API key in the .env file before starting the chatbot.")
            print("Get your API key from: https://platform.openai.com/api-keys")
            return False
        print("🟢 Using OpenAI")
        return True

def launch_streamlit():
    """Launch the Streamlit web interface."""
    print("🚀 Launching Streamlit Web Interface...")
    print("📍 URL: http://localhost:8501")
    print("💡 Use Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Change to parent directory and run the app
        os.chdir(os.path.join(os.path.dirname(__file__), '..'))
        subprocess.run(["streamlit", "run", "src/web/app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Streamlit server stopped.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching Streamlit: {e}")
    except FileNotFoundError:
        print("❌ Streamlit not found. Please install it with: pip install streamlit")

def launch_flask():
    """Launch the Flask web interface."""
    print("🚀 Launching Flask Web Interface...")
    print("📍 URL: http://localhost:5000")
    print("💡 Use Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Change to parent directory and run the app
        os.chdir(os.path.join(os.path.dirname(__file__), '..'))
        subprocess.run([sys.executable, "src/web/flask_app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Flask server stopped.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching Flask: {e}")
    except FileNotFoundError:
        print("❌ Python not found in PATH")

def main():
    """Main function with argument parsing."""
    parser = argparse.ArgumentParser(description="Launch Document Chatbot Web Interface")
    parser.add_argument(
        "--ui", 
        choices=["streamlit", "flask", "both"], 
        default="streamlit",
        help="Choose which web interface to launch (default: streamlit)"
    )
    parser.add_argument(
        "--check-only", 
        action="store_true",
        help="Only check configuration without launching"
    )
    
    args = parser.parse_args()
    
    print("🤖 Document Chatbot Launcher")
    print("=" * 40)
    
    # Check API key
    api_key_ok = check_api_key()
    if not api_key_ok and not args.check_only:
        print("\n❌ Cannot start without API key configuration.")
        return 1
    
    if args.check_only:
        print("✅ Configuration check complete.")
        return 0
    
    if args.ui == "streamlit":
        launch_streamlit()
    elif args.ui == "flask":
        launch_flask()
    elif args.ui == "both":
        print("🚀 Launching both interfaces...")
        print("📍 Streamlit: http://localhost:8501")
        print("📍 Flask: http://localhost:5000")
        print("💡 Use Ctrl+C to stop both servers")
        print("-" * 50)
        
        try:
            # Change to parent directory
            os.chdir(os.path.join(os.path.dirname(__file__), '..'))
            
            # Launch both in parallel
            streamlit_proc = subprocess.Popen(["streamlit", "run", "src/web/app.py"])
            flask_proc = subprocess.Popen([sys.executable, "src/web/flask_app.py"])
            
            # Wait for either to finish
            while streamlit_proc.poll() is None and flask_proc.poll() is None:
                pass
                
        except KeyboardInterrupt:
            print("\n👋 Stopping both servers...")
            streamlit_proc.terminate()
            flask_proc.terminate()
        except Exception as e:
            print(f"❌ Error launching servers: {e}")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
