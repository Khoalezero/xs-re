import json
import httpx
from typing import List, Dict, Optional, AsyncGenerator
from packages_top.xsschema import EmbedRequest, EmbedResponse, GenerateRequest, GenerateResponse
from packages_top.xsfetch import xsfetch

class BaseCompatibleProvider:
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    async def generate_text(self, request: GenerateRequest) -> GenerateResponse:
        url = f"{self.base_url}/chat/completions"
        payload = {
            "model": request.model,
            "messages": [m.dict() for m in request.messages],
            **(request.options or {})
        }
        res = await xsfetch.post(url, headers=self.headers, json_data=payload)
        text = res["choices"][0]["message"]["content"]
        return GenerateResponse(text=text, model=request.model, usage={})

    async def stream_text(self, request: GenerateRequest) -> AsyncGenerator[str, None]:
        url = f"{self.base_url}/chat/completions"
        payload = {
            "model": request.model,
            "messages": [m.dict() for m in request.messages],
            "stream": True,
            **(request.options or {})
        }
        async for line in xsfetch.stream_post(url, headers=self.headers, json_data=payload):
            if line.startswith("data: "):
                data = line[len("data: "):].strip()
                if data == "[DONE]":
                    break
                try:
                    chunk = json.loads(data)
                    content = chunk["choices"][0]["delta"].get("content", "")
                    if content:
                        yield content
                except:
                    continue

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        url = f"{self.base_url}/embeddings"
        payload = {
            "model": request.model,
            "input": request.input
        }
        res = await xsfetch.post(url, headers=self.headers, json_data=payload)
        vector = res["data"][0]["embedding"]
        return EmbedResponse(embedding=vector, model=request.model, usage={})
