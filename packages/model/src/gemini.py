import os
from .openai import OpenAIProvider
from packages_top.xsschema import EmbedRequest, EmbedResponse
from packages_top.xsfetch import xsfetch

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

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        # Gemini dùng API riêng, không hỗ trợ /openai/embeddings
        # Endpoint chuẩn: https://generativelanguage.googleapis.com/v1beta/models/{model}:embedContent
        # API key phải truyền qua query param ?key= vì Google không nhận header với một số client
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{request.model}:embedContent?key={self.api_key}"
        headers = {
            "Content-Type": "application/json"
        }
        payload = {
            "content": {
                "parts": [{"text": request.input}]
            }
        }
        res = await xsfetch.post(url, headers=headers, json_data=payload)

        embedding_vector = []
        if "embedding" in res:
            embedding_vector = res["embedding"].get("values", [])

        return EmbedResponse(
            embedding=embedding_vector,
            model=request.model,
            usage={}
        )
