from pydantic import BaseModel
from dotenv import load_dotenv
import os
from typing import Optional

load_dotenv()

class Settings(BaseModel):
    env: str = os.getenv("ENV", "dev")

    # Monitoring
    sentry_dsn: Optional[str] = os.getenv("SENTRY_DSN")

    # OpenAI
    openai_api_key: Optional[str] = os.getenv("OPENAI_API_KEY")
    openai_base_url: Optional[str] = os.getenv("OPENAI_BASE_URL")

    # Object storage (S3-compatible)
    aws_access_key_id: Optional[str] = os.getenv("AWS_ACCESS_KEY_ID")
    aws_secret_access_key: Optional[str] = os.getenv("AWS_SECRET_ACCESS_KEY")
    aws_region: Optional[str] = os.getenv("AWS_DEFAULT_REGION")
    s3_bucket: Optional[str] = os.getenv("AWS_S3_BUCKET")

    # Analytics
    posthog_key: Optional[str] = os.getenv("POSTHOG_KEY")
    posthog_host: Optional[str] = os.getenv("POSTHOG_HOST", "https://app.posthog.com")

    # WordPress
    wordpress_auth_header: Optional[str] = os.getenv("WORDPRESS_AUTH_HEADER")
    wordpress_user_agent: str = os.getenv("WORDPRESS_USER_AGENT", "NNRoadPublisher/1.0")
    wordpress_publish_key: Optional[str] = os.getenv("WORDPRESS_PUBLISH_KEY")

settings = Settings()
