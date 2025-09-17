# DocuMind Configuration 🔧

This directory contains configuration templates and examples for DocuMind.

## Files

- **`.env.example`** - Template for environment variables and API configuration

## Usage

### Initial Setup
```bash
# Copy template to create your configuration
cp config/.env.example .env

# Edit with your API keys
nano .env  # or any text editor
```

### Automated Setup
The setup tools will automatically copy this template:
```bash
# This will use the template automatically
python setup/portable_setup.py
python setup/easy_config.py
```

## Configuration Options

### AI Provider Selection

#### Azure OpenAI (Recommended for Enterprise)
```env
USE_AZURE_OPENAI=true
AZURE_OPENAI_API_KEY=your_azure_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-06-01
AZURE_CHAT_DEPLOYMENT_NAME=gpt-4
AZURE_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002
```

**Benefits:**
- ✅ Enterprise-grade security
- ✅ Data residency control
- ✅ Compliance features
- ✅ Dedicated capacity options

#### OpenAI (Simple Setup)
```env
USE_AZURE_OPENAI=false
OPENAI_API_KEY=your_openai_api_key_here
```

**Benefits:**
- ✅ Easy to get started
- ✅ Latest models available
- ✅ Simple API key setup

### Application Settings
```env
# Application Branding
APP_TITLE=DocuMind
APP_ICON=🤖
APP_DESCRIPTION=Intelligent Document Chatbot

# Document Processing
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
MAX_FILE_SIZE_MB=10
SUPPORTED_EXTENSIONS=pdf,docx,txt

# Performance Settings
ENABLE_CACHING=true
CACHE_TTL_SECONDS=3600
MAX_WORKERS=4
```

### Security Settings
```env
# Security Configuration
SECURE_MODE=true
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=3600
ALLOWED_ORIGINS=localhost,127.0.0.1

# Authentication (Optional)
ENABLE_AUTH=false
AUTH_SECRET_KEY=your-secret-key-here
SESSION_TIMEOUT=3600
```

### Database Configuration
```env
# Vector Database
VECTOR_DB_TYPE=chromadb
VECTOR_DB_PATH=data/chroma_db
VECTOR_DB_COLLECTION=documents

# Search Settings
SIMILARITY_THRESHOLD=0.7
MAX_SEARCH_RESULTS=5
SEARCH_ALGORITHM=cosine
```

### Logging Configuration
```env
# Logging Settings
LOG_LEVEL=INFO
LOG_FILE=logs/documind.log
LOG_FORMAT=detailed
LOG_ROTATION=daily
LOG_MAX_SIZE=10MB
```

## Getting API Keys

### Azure OpenAI Setup

1. **Create Azure Account**
   - Go to [portal.azure.com](https://portal.azure.com)
   - Sign up or log in to your account

2. **Create Azure OpenAI Resource**
   ```bash
   # Using Azure CLI
   az cognitiveservices account create \
     --name "your-openai-resource" \
     --resource-group "your-resource-group" \
     --kind "OpenAI" \
     --sku "S0" \
     --location "eastus"
   ```

3. **Deploy Models**
   - Deploy a chat model (e.g., gpt-4, gpt-35-turbo)
   - Deploy an embedding model (e.g., text-embedding-ada-002)

4. **Get Keys and Endpoint**
   - Copy the API key from Azure portal
   - Copy the endpoint URL
   - Note your deployment names

### OpenAI Setup

1. **Create OpenAI Account**
   - Go to [platform.openai.com](https://platform.openai.com)
   - Sign up for an account

2. **Generate API Key**
   - Go to API Keys section
   - Create a new secret key
   - Copy the key immediately (it won't be shown again)

3. **Set Usage Limits**
   - Configure billing limits
   - Set up usage monitoring

## Environment Variables Reference

### Required Variables
| Variable | Description | Example |
|----------|-------------|---------|
| `USE_AZURE_OPENAI` | Whether to use Azure OpenAI | `true` or `false` |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | `abc123...` |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI endpoint URL | `https://your-resource.openai.azure.com/` |
| `OPENAI_API_KEY` | OpenAI API key | `sk-...` |

### Optional Variables
| Variable | Default | Description |
|----------|---------|-------------|
| `APP_TITLE` | `DocuMind` | Application title |
| `CHUNK_SIZE` | `1000` | Document chunk size |
| `MAX_FILE_SIZE_MB` | `10` | Maximum upload size |
| `LOG_LEVEL` | `INFO` | Logging verbosity |

## Configuration Validation

### Automated Validation
```bash
# Test configuration
python -c "from src.core.config import Config; config = Config(); print('✅ Configuration valid')"

# Test API connection
python setup/easy_config.py --test-connection
```

### Manual Validation
1. **Check .env file exists** in project root
2. **Verify API keys** are not empty
3. **Test API connection** using configuration tool
4. **Validate endpoints** format and accessibility

## Security Best Practices

### API Key Security
- ✅ **Never commit** `.env` files to version control
- ✅ **Use environment-specific** configuration files
- ✅ **Rotate keys regularly** per security policy
- ✅ **Monitor usage** for unexpected activity
- ✅ **Set usage limits** to prevent overages

### Access Control
```env
# Restrict access
ALLOWED_IPS=192.168.1.0/24,10.0.0.0/8
ENABLE_CORS=false
SECURE_HEADERS=true
```

### Data Protection
```env
# Encryption settings
ENCRYPT_UPLOADS=true
ENCRYPT_DATABASE=true
SECURE_TEMPORARY_FILES=true
```

## Troubleshooting

### Common Configuration Issues

#### Missing API Keys
```bash
# Check if .env file exists
ls -la .env

# Verify variables are set
python -c "import os; print(os.getenv('AZURE_OPENAI_API_KEY', 'NOT SET'))"
```

#### Invalid Endpoints
```bash
# Test connectivity
curl -I https://your-resource.openai.azure.com/

# Verify SSL certificate
openssl s_client -connect your-resource.openai.azure.com:443
```

#### Permission Issues
```bash
# Check file permissions
ls -la .env

# Fix permissions
chmod 600 .env  # Read/write for owner only
```

### Configuration Recovery
```bash
# Reset to defaults
cp config/.env.example .env

# Reconfigure
python setup/easy_config.py
```

## Advanced Configuration

### Multiple Environments
```bash
# Development
cp config/.env.example .env.development

# Production  
cp config/.env.example .env.production

# Load specific environment
export DOCUMIND_ENV=production
```

### Custom Models
```env
# Custom model configuration
AZURE_CHAT_DEPLOYMENT_NAME=my-custom-gpt4
AZURE_EMBEDDING_DEPLOYMENT_NAME=my-custom-embeddings
MODEL_TEMPERATURE=0.7
MODEL_MAX_TOKENS=2000
```

### Integration Settings
```env
# External integrations
WEBHOOK_URL=https://your-webhook.com/endpoint
SLACK_BOT_TOKEN=xoxb-your-token
TEAMS_WEBHOOK=https://outlook.office.com/webhook/...
```