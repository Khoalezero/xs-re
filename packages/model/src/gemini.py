import os
from .openai import OpenAIProvider

class GeminiProvider(OpenAIProvider):
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://generativelanguage.googleapis.com/v1beta/openai"
    ):
        # Google cung cấp endpoint tương thích OpenAI, dùng lại toàn bộ logic!
        resolved_key = api_key or os.getenv("GEMINI_API_KEY", "")
        if not resolved_key:
            raise ValueError(
                "Thiếu Gemini API key! "
                "Truyền vào api_key=... hoặc đặt biến môi trường GEMINI_API_KEY trong file .env"
            )
        super().__init__(api_key=resolved_key, base_url=base_url)
