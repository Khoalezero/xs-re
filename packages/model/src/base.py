from abc import ABC, abstractmethod
from typing import AsyncGenerator
from packages_top.xsschema import GenerateRequest, GenerateResponse, EmbedRequest, EmbedResponse

class BaseProvider(ABC):
    def __init__(self, api_key: str = "", base_url: str = ""):
        self.api_key = api_key
        self.base_url = base_url

    @abstractmethod
    async def generate_text(self, request: GenerateRequest) -> GenerateResponse:
        pass

    @abstractmethod
    async def stream_text(self, request: GenerateRequest) -> AsyncGenerator[str, None]:
        pass

    @abstractmethod
    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        pass
