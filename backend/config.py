import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()


class Settings:
    # Application settings
    app_name: str = "AI-Powered LinkedIn Content Automation"
    app_version: str = "1.0.0"

    # Azure OpenAI settings
    azure_openai_api_key: str = os.getenv("AZURE_OPENAI_API_KEY", "")
    azure_openai_endpoint: str = os.getenv("AZURE_OPENAI_ENDPOINT", "")
    azure_openai_deployment: str = os.getenv("AZURE_OPENAI_DEPLOYMENT", "")
    azure_openai_model: str = os.getenv("AZURE_OPENAI_MODEL", "")
    azure_openai_api_version: str = os.getenv("AZURE_OPENAI_API_VERSION", "")


settings = Settings()
