import os
import json
import re
from typing import AsyncGenerator
from .compatible import BaseCompatibleProvider
from packages_top.xsschema import EmbedRequest, EmbedResponse, GenerateRequest, GenerateResponse
from packages_top.xsfetch import xsfetch

class GeminiProvider(BaseCompatibleProvider):
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://generativelanguage.googleapis.com/v1beta"
    ):
        resolved_key = api_key or os.getenv("GEMINI_API_KEY", "")
        if not resolved_key:
            raise ValueError("Thiếu Gemini API key!")
        super().__init__(api_key=resolved_key, base_url=base_url)

    async def generate_text(self, request: GenerateRequest) -> GenerateResponse:
        url = f"{self.base_url}/models/{request.model}:generateContent?key={self.api_key}"
        contents = []
        for m in request.messages:
            role = 'user' if m.role == 'user' else 'model'
            contents.append({"role": role, "parts": [{"text": m.content}]})
            
        payload = {
            "contents": contents,
            "generationConfig": {
                "temperature": request.temperature,
                "maxOutputTokens": request.max_tokens,
                **(request.options or {})
            }
        }
        res = await xsfetch.post(url, headers={"Content-Type": "application/json"}, json_data=payload)
        
        text = ""
        if "candidates" in res and len(res["candidates"]) > 0:
            candidate = res["candidates"][0]
            if "content" in candidate and "parts" in candidate["content"]:
                text = candidate["content"]["parts"][0].get("text", "")
        elif "error" in res:
            raise Exception(f"Google AI API Error: {res['error'].get('message')}")
                
        return GenerateResponse(text=text, model=request.model, usage={})

    async def stream_text(self, request: GenerateRequest) -> AsyncGenerator[str, None]:
        url = f"{self.base_url}/models/{request.model}:streamGenerateContent?key={self.api_key}"
        contents = []
        for m in request.messages:
            role = 'user' if m.role == 'user' else 'model'
            contents.append({"role": role, "parts": [{"text": m.content}]})
            
        payload = {
            "contents": contents,
            "generationConfig": {
                "temperature": request.temperature,
                "maxOutputTokens": request.max_tokens,
                **(request.options or {})
            }
        }
        
        async for line in xsfetch.stream_post(url, headers={"Content-Type": "application/json"}, json_data=payload):
            # Dùng Regex để tách text từ chunk của Google
            m = re.search(r'"text":\s*"((?:[^"\\]|\\.)*)"', line)
            if m:
                # Decode ký tự unicode
                try:
                    text = json.loads('"' + m.group(1) + '"')
                    yield text
                except:
                    continue

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        url = f"{self.base_url}/models/{request.model}:embedContent?key={self.api_key}"
        payload = {"content": {"parts": [{"text": request.input}]}}
        res = await xsfetch.post(url, headers={"Content-Type": "application/json"}, json_data=payload)
        embedding_vector = []
        if "embedding" in res:
            embedding_vector = res["embedding"].get("values", [])
        return EmbedResponse(embedding=embedding_vector, model=request.model, usage={})
