# Document Chatbot Setup Script for Windows
# Run this script in PowerShell to set up the document chatbot

Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "🤖 Document Chatbot Setup for Windows" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "Python (\d+)\.(\d+)") {
        $majorVersion = [int]$matches[1]
        $minorVersion = [int]$matches[2]
        
        if ($majorVersion -lt 3 -or ($majorVersion -eq 3 -and $minorVersion -lt 8)) {
            Write-Host "❌ Error: Python 3.8 or higher is required." -ForegroundColor Red
            Write-Host "Current version: $pythonVersion" -ForegroundColor Red
            exit 1
        }
        Write-Host "✅ Python version: $pythonVersion" -ForegroundColor Green
    }
} catch {
    Write-Host "❌ Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    Write-Host "Download from: https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}

# Check if pip is available
Write-Host "Checking pip installation..." -ForegroundColor Yellow
try {
    $pipVersion = pip --version 2>&1
    Write-Host "✅ Pip is available: $pipVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Pip not found. Please ensure pip is installed." -ForegroundColor Red
    exit 1
}

# Install dependencies
Write-Host ""
Write-Host "📦 Installing dependencies..." -ForegroundColor Yellow
try {
    pip install -r requirements.txt
    Write-Host "✅ Dependencies installed successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ Error installing dependencies. Please check your internet connection." -ForegroundColor Red
    exit 1
}

# Set up environment file
Write-Host ""
Write-Host "🔧 Setting up environment file..." -ForegroundColor Yellow

if (-not (Test-Path ".env.example")) {
    Write-Host "❌ Error: .env.example file not found." -ForegroundColor Red
    exit 1
}

if (Test-Path ".env") {
    $overwrite = Read-Host "⚠️  .env file already exists. Overwrite? (y/N)"
    if ($overwrite.ToLower() -ne 'y') {
        Write-Host "✅ Keeping existing .env file." -ForegroundColor Green
    } else {
        Copy-Item ".env.example" ".env" -Force
        Write-Host "✅ Created .env file from template." -ForegroundColor Green
    }
} else {
    Copy-Item ".env.example" ".env"
    Write-Host "✅ Created .env file from template." -ForegroundColor Green
}

# Prompt for OpenAI API key
Write-Host ""
Write-Host "🔑 API Key Setup" -ForegroundColor Yellow
Write-Host "You need an OpenAI API key to use this chatbot."
Write-Host "Get your API key from: https://platform.openai.com/api-keys" -ForegroundColor Cyan

$apiKey = Read-Host "Enter your OpenAI API key (or press Enter to skip)"

if ($apiKey) {
    $envContent = Get-Content ".env" -Raw
    $envContent = $envContent -replace "your_openai_api_key_here", $apiKey
    Set-Content ".env" -Value $envContent
    Write-Host "✅ API key saved to .env file." -ForegroundColor Green
} else {
    Write-Host "⚠️  Skipped API key setup. You'll need to edit .env manually." -ForegroundColor Yellow
}

# Create directories
Write-Host ""
Write-Host "📁 Creating directories..." -ForegroundColor Yellow

$directories = @("chroma_db", "temp")
foreach ($dir in $directories) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir | Out-Null
    }
}
Write-Host "✅ Directories created." -ForegroundColor Green

# Test imports
Write-Host ""
Write-Host "🧪 Testing installation..." -ForegroundColor Yellow
try {
    python -c "import streamlit, langchain, chromadb, openai; print('All packages imported successfully')"
    Write-Host "✅ All required packages imported successfully." -ForegroundColor Green
} catch {
    Write-Host "❌ Some packages failed to import. Please check the installation." -ForegroundColor Red
}

# Print completion message
Write-Host ""
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "🎉 Setup Complete!" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Make sure your OpenAI API key is set in the .env file"
Write-Host "2. Run the application: streamlit run app.py"
Write-Host "3. Upload some documents and start chatting!"
Write-Host ""
Write-Host "For help, see README.md or the sample documents." -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan

Write-Host ""
$runNow = Read-Host "Would you like to start the application now? (y/N)"
if ($runNow.ToLower() -eq 'y') {
    Write-Host "🚀 Starting the Document Chatbot..." -ForegroundColor Green
    streamlit run app.py
}
