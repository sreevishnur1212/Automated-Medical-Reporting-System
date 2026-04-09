cat > src/utils/config.py << 'EOF'
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field

class Config(BaseSettings):
    huggingface_token: Optional[str] = Field(default=None, env="HUGGINGFACE_TOKEN")
    confidence_threshold: float = Field(default=0.75, env="CONFIDENCE_THRESHOLD")
    require_review: bool = Field(default=True, env="REQUIRE_REVIEW")
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    
    class Config:
        env_file = ".env"
EOF