import httpx
from typing import Dict, Any, AsyncGenerator

class XSClient:
    def __init__(self):
        self._client = httpx.AsyncClient(timeout=120.0)
        
    async def post(self, url: str, headers: Dict[str, str], json_data: Dict[str, Any]) -> Dict[str, Any]:
        response = await self._client.post(url, headers=headers, json=json_data)
        response.raise_for_status()
        return response.json()
        
    async def stream_post(self, url: str, headers: Dict[str, str], json_data: Dict[str, Any]) -> AsyncGenerator[str, None]:
        async with self._client.stream("POST", url, headers=headers, json=json_data) as response:
            response.raise_for_status()
            async for line in response.aiter_lines():
                if line:
                    yield line

    async def close(self):
        await self._client.aclose()

xsfetch = XSClient()
