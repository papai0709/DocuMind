# DocuMind Quick Start Guide 🚀

## For Complete Beginners

**Want to chat with your documents in under 5 minutes? This guide is for you!**

## Prerequisites

You only need Python installed on your computer:

### Windows
1. Go to [python.org](https://python.org)
2. Download Python 3.8 or higher
3. **Important**: Check "Add Python to PATH" during installation

### Mac
```bash
# Using Homebrew (recommended)
brew install python

# Or download from python.org
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

## Step 1: Get DocuMind

### Option A: Download ZIP
1. Download DocuMind as ZIP file
2. Extract to your desired folder
3. Open terminal/command prompt in that folder

### Option B: Git Clone
```bash
git clone https://github.com/papai0709/DocuMind.git
cd DocuMind
```

## Step 2: Launch DocuMind

Choose your platform:

### Windows Users
```bash
# Double-click this file or run in Command Prompt:
run_windows.bat
```

### Mac/Linux Users
```bash
# In Terminal:
./run_unix.sh
```

### Universal (All Platforms)
```bash
python launch.py
```

**That's it!** DocuMind will:
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Guide you through configuration
- ✅ Launch the interface

## Step 3: First-Time Configuration

When DocuMind first starts, you'll see a configuration screen:

### Option 1: Azure OpenAI (Recommended)
1. Get your Azure OpenAI key from Azure Portal
2. Enter your:
   - API Key
   - Endpoint URL (e.g., `https://your-resource.openai.azure.com/`)
   - Deployment names for chat and embeddings

### Option 2: OpenAI
1. Get your API key from openai.com
2. Enter just your API key

### Need Help with API Keys?
- **Azure OpenAI**: Follow [Azure's guide](https://docs.microsoft.com/en-us/azure/cognitive-services/openai/)
- **OpenAI**: Visit [platform.openai.com](https://platform.openai.com/api-keys)

## Step 4: Start Chatting!

1. **Web Interface Opens**: DocuMind launches at `http://localhost:8501`
2. **Upload Documents**: Click "Upload" and select your PDF, DOCX, or TXT files
3. **Ask Questions**: Type any question about your documents
4. **Get Answers**: DocuMind will answer with source citations

## Quick Example

Let's say you upload a technical manual:

1. Upload `user_manual.pdf`
2. Ask: "How do I reset the password?"
3. Get: Detailed answer with page references from your manual!

## Troubleshooting

### "Python not found"
- **Windows**: Reinstall Python with "Add to PATH" checked
- **Mac**: Install with Homebrew: `brew install python`
- **Linux**: Install with: `sudo apt install python3`

### "Permission denied" (Mac/Linux)
```bash
chmod +x run_unix.sh
./run_unix.sh
```

### "Port already in use"
- Close other applications using port 8501
- Or restart your computer

### Configuration Issues
```bash
# Reconfigure anytime:
python easy_config.py
```

## What Each File Does

| File | Purpose | When to Use |
|------|---------|-------------|
| `launch.py` | Universal launcher | Works on all platforms |
| `run_windows.bat` | Windows launcher | Double-click on Windows |
| `run_unix.sh` | Mac/Linux launcher | Best for Mac/Linux |
| `portable_setup.py` | Full setup tool | First-time installation |
| `easy_config.py` | Configuration tool | Change API keys |

## Next Steps

### Advanced Features
- **Flask API**: Access via `http://localhost:5000` for programmatic use
- **Custom Models**: Configure different AI models in settings
- **Batch Processing**: Upload multiple documents at once

### Performance Tips
- **Larger Documents**: Increase chunk size for better context
- **More Memory**: Close other applications for faster processing
- **SSD Storage**: Store database on SSD for faster retrieval

## Common Use Cases

### 📚 Research
- Upload academic papers
- Ask comparative questions
- Get citations and sources

### 💼 Business
- Upload policy documents
- Query procedures and guidelines
- Find specific information quickly

### 📖 Personal
- Upload ebooks or manuals
- Ask questions about content
- Create study guides

## Support

### Getting Help
1. Check the full README.md
2. Run diagnostics: `python tests/test_setup.py`
3. Open GitHub issue with error details

### Community
- Share your use cases
- Contribute improvements
- Help other users

---

**🎉 Congratulations!** You're now ready to make your documents intelligent. Happy chatting!

---

## One-Liner Summary

**Windows**: Download → Double-click `run_windows.bat` → Enter API key → Upload documents → Start chatting!

**Mac/Linux**: Download → Run `./run_unix.sh` → Enter API key → Upload documents → Start chatting!