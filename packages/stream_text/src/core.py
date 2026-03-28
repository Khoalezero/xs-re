from typing import List, AsyncGenerator
from packages_top.xsschema import Message, GenerateRequest
from packages.generate_text.src.core import _resolve_provider


async def stream_text(model: str, messages: List[dict | Message], **kwargs) -> AsyncGenerator[str, None]:
    """Sinh văn bản theo thời gian thực (streaming) từ model chỉ định."""
    provider, clean_model = _resolve_provider(model)

    parsed_messages = []
    for m in messages:
        if isinstance(m, dict):
            parsed_messages.append(Message(**m))
        else:
            parsed_messages.append(m)

    req = GenerateRequest(
        model=clean_model,
        messages=parsed_messages,
        stream=True,
        **kwargs
    )

    async for chunk in provider.stream_text(req):
        yield chunk
