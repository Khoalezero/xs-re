import os
from .compatible import BaseCompatibleProvider

class OpenRouterProvider(BaseCompatibleProvider):
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://openrouter.ai/api/v1"
    ):
        # Ưu tiên: tham số truyền vào → biến môi trường → báo lỗi
        resolved_key = api_key or os.getenv("OPENROUTER_API_KEY", "")
        if not resolved_key:
            raise ValueError(
                "Thiếu OpenRouter API key! "
                "Truyền vào api_key=... hoặc đặt biến môi trường OPENROUTER_API_KEY trong file .env"
            )
        super().__init__(api_key=resolved_key, base_url=base_url)
