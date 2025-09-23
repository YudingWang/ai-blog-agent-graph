import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

def str2bool(v: str, default: bool=False) -> bool:
    if v is None:
        return default
    return v.strip().lower() in ("1","true","yes","y","on")

@dataclass
class Settings:
    openai_api_key: str = os.getenv("OPENAI_API_KEY","")
    openai_model: str = os.getenv("OPENAI_MODEL","gpt-4.1-mini")
    openai_timeout: int = int(os.getenv("OPENAI_TIMEOUT","60"))
    openai_max_retries: int = int(os.getenv("OPENAI_MAX_RETRIES","3"))
    openai_temperature: float = float(os.getenv("OPENAI_TEMPERATURE","0.4"))

    wp_enabled: bool = str2bool(os.getenv("WP_ENABLED","true"), True)
    wp_base_url: str = os.getenv("WP_BASE_URL","").rstrip("/")
    wp_username: str = os.getenv("WP_USERNAME","")
    wp_password: str = os.getenv("WP_PASSWORD","")
    wp_publish_immediately: bool = str2bool(os.getenv("WP_PUBLISH_IMMEDIATELY","true"), True)
    wp_rankmath_enable: bool = str2bool(os.getenv("WP_RANKMATH_ENABLE","true"), True)
    wp_auth_header: str = os.getenv("WORDPRESS_AUTH_HEADER","")
    wp_user_agent: str = os.getenv("WORDPRESS_USER_AGENT","NNRoadPublisher/1.0")
    wp_publish_key: str = os.getenv("WORDPRESS_PUBLISH_KEY","")

    default_category_id: int = int(os.getenv("DEFAULT_CATEGORY_ID","0"))
    default_status: str = os.getenv("DEFAULT_STATUS","draft")

settings = Settings()
