import os
from .base import BaseProvider
import json
from typing import AsyncGenerator
from packages_top.xsschema import GenerateRequest, GenerateResponse, EmbedRequest, EmbedResponse
from packages_top.xsfetch import xsfetch

class OpenAIProvider(BaseProvider):
    def __init__(self, api_key: str = "", base_url: str = "https://api.openai.com/v1"):
        # Ưu tiên: tham số truyền vào → biến môi trường
        resolved_key = api_key or os.getenv("OPENAI_API_KEY", "")
        super().__init__(api_key=resolved_key, base_url=base_url)

    async def generate_text(self, request: GenerateRequest) -> GenerateResponse:
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        payload = {
            "model": request.model,
            "messages": [msg.model_dump() for msg in request.messages],
            "temperature": request.temperature,
            "stream": False
        }
        res = await xsfetch.post(url, headers=headers, json_data=payload)
        
        usage = res.get("usage", {})
        return GenerateResponse(
            text=res["choices"][0]["message"]["content"],
            model=request.model,
            usage={"prompt_tokens": usage.get("prompt_tokens", 0), "completion_tokens": usage.get("completion_tokens", 0)},
            finish_reason=res["choices"][0].get("finish_reason", "stop")
        )

    async def stream_text(self, request: GenerateRequest) -> AsyncGenerator[str, None]:
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        payload = {
            "model": request.model,
            "messages": [msg.model_dump() for msg in request.messages],
            "temperature": request.temperature,
            "stream": True
        }
        
        async for line in xsfetch.stream_post(url, headers=headers, json_data=payload):
            if line.startswith("data: "):
                data_str = line[6:]
                if data_str.strip() == "[DONE]":
                    break
                try:
                    data = json.loads(data_str)
                    delta = data["choices"][0].get("delta", {})
                    if "content" in delta:
                        yield delta["content"]
                except Exception:
                    continue

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        url = f"{self.base_url}/embeddings"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "User-Agent": "Mozilla/5.0"
        }
        payload = {
            "model": request.model,
            "input": request.input
        }
        res = await xsfetch.post(url, headers=headers, json_data=payload)
        
        usage = res.get("usage", {})
        # OpenAI returns {"data": [{"embedding": [...]}]}
        embedding_vector = []
        if "data" in res and len(res["data"]) > 0:
            embedding_vector = res["data"][0].get("embedding", [])
            
        return EmbedResponse(
            embedding=embedding_vector,
            model=request.model,
            usage={"prompt_tokens": usage.get("prompt_tokens", 0)}
        )
