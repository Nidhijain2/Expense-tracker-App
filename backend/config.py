import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    MCP_SERVER_URL = os.getenv("MCP_SERVER_URL")
    ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "*")

    @staticmethod
    def validate():
        required = ["SECRET_KEY", "JWT_SECRET_KEY", "DATABASE_URL", "ANTHROPIC_API_KEY", "MCP_SERVER_URL"]
        missing = [k for k in required if not os.getenv(k)]
        if missing:
            raise EnvironmentError(f"Missing required env vars: {', '.join(missing)}")
