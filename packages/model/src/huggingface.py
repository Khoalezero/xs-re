import os
from .openai import OpenAIProvider

class HuggingFaceProvider(OpenAIProvider):
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://router.huggingface.co/v1"
    ):
        # Ưu tiên: tham số truyền vào → biến môi trường → báo lỗi
        resolved_key = api_key or os.getenv("HF_TOKEN", "")
        if not resolved_key:
            raise ValueError(
                "Thiếu HuggingFace API key! "
                "Truyền vào api_key=... hoặc đặt biến môi trường HF_TOKEN trong file .env"
            )
        super().__init__(api_key=resolved_key, base_url=base_url)
