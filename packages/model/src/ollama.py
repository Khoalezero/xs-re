import json
from typing import AsyncGenerator
from .base import BaseProvider
from packages_top.xsschema import GenerateRequest, GenerateResponse, EmbedRequest, EmbedResponse
from packages_top.xsfetch import xsfetch

class OllamaProvider(BaseProvider):
    def __init__(self, base_url: str = "http://localhost:11434"):
        super().__init__(base_url=base_url)

    async def generate_text(self, request: GenerateRequest) -> GenerateResponse:
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": request.model,
            "messages": [msg.model_dump() for msg in request.messages],
            "stream": False,
            "options": {"temperature": request.temperature}
        }
        res = await xsfetch.post(url, headers={}, json_data=payload)
        return GenerateResponse(
            text=res["message"]["content"],
            model=request.model,
            usage={"prompt_tokens": res.get("prompt_eval_count", 0), "completion_tokens": res.get("eval_count", 0)},
            finish_reason=res.get("done_reason", "stop")
        )

    async def stream_text(self, request: GenerateRequest) -> AsyncGenerator[str, None]:
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": request.model,
            "messages": [msg.model_dump() for msg in request.messages],
            "stream": True,
            "options": {"temperature": request.temperature}
        }
        async for line in xsfetch.stream_post(url, headers={}, json_data=payload):
            try:
                data = json.loads(line)
                if "message" in data and "content" in data["message"]:
                    yield data["message"]["content"]
            except Exception:
                continue

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        url = f"{self.base_url}/api/embeddings"
        payload = {
            "model": request.model,
            "prompt": request.input
        }
        res = await xsfetch.post(url, headers={}, json_data=payload)
        return EmbedResponse(
            embedding=res.get("embedding", []),
            model=request.model,
            usage={}
        )
