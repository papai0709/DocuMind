import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Azure OpenAI Configuration (Primary)
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")
AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-35-turbo")
AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME", "text-embedding-ada-002")

# GitHub Models Configuration
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_MODEL = os.getenv("GITHUB_MODEL", "gpt-4o-mini")
GITHUB_EMBEDDING_MODEL = os.getenv("GITHUB_EMBEDDING_MODEL", "text-embedding-3-small")
GITHUB_ENDPOINT = "https://models.inference.ai.azure.com"

# Legacy OpenAI Configuration (Fallback)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")


def _is_placeholder(value: str | None) -> bool:
    """Treat common template values as unset to avoid selecting a broken provider."""
    if not value:
        return True

    lowered = value.strip().lower()
    placeholders = {
        "your_azure_openai_api_key_here",
        "your_openai_api_key_here",
        "your_key_here",
        "your_github_token_here",
        "change-me",
    }

    return lowered in placeholders


def _is_valid_github_token(token: str | None) -> bool:
    """GitHub Models tokens should be personal access tokens."""
    if _is_placeholder(token):
        return False
    token = token.strip()
    return token.startswith("github_pat_") or token.startswith("ghp_")

# Determine which API to use (priority: Azure > GitHub > OpenAI)
USE_AZURE_OPENAI = bool(
    AZURE_OPENAI_API_KEY
    and AZURE_OPENAI_ENDPOINT
    and not _is_placeholder(AZURE_OPENAI_API_KEY)
    and "your-resource" not in AZURE_OPENAI_ENDPOINT.lower()
)
USE_GITHUB_MODELS = bool(_is_valid_github_token(GITHUB_TOKEN) and not USE_AZURE_OPENAI)

# API Keys (for backward compatibility)
if USE_AZURE_OPENAI:
    # Use Azure OpenAI as primary
    PRIMARY_API_KEY = AZURE_OPENAI_API_KEY
    print("🔵 Using Azure OpenAI")
elif USE_GITHUB_MODELS:
    # Use GitHub Models
    PRIMARY_API_KEY = GITHUB_TOKEN
    print("🟣 Using GitHub Models")
else:
    # Fallback to regular OpenAI
    PRIMARY_API_KEY = OPENAI_API_KEY
    print("🟢 Using OpenAI")

# Database settings
CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "./chroma_db")

# Model configurations
DEFAULT_LLM_MODEL = os.getenv("DEFAULT_LLM_MODEL", "gpt-3.5-turbo")
if USE_GITHUB_MODELS:
    DEFAULT_EMBEDDING_MODEL = GITHUB_EMBEDDING_MODEL
else:
    DEFAULT_EMBEDDING_MODEL = os.getenv("DEFAULT_EMBEDDING_MODEL", "text-embedding-ada-002")

# Text processing settings
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))

# Supported file types
SUPPORTED_FILE_TYPES = [".pdf", ".docx", ".txt"]

# App settings
APP_TITLE = "Document Chatbot"
APP_ICON = "🤖"
MAX_FILE_SIZE_MB = 10
