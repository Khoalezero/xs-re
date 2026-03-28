from typing import List, Union
from packages_top.xsschema import Message, GenerateRequest
from packages.model import OllamaProvider, OpenAIProvider, HuggingFaceProvider, OpenRouterProvider, GeminiProvider


def _resolve_provider(model_string: str):
    """Phân tích tiền tố model để chọn đúng Provider."""
    if model_string.startswith("ollama/"):
        return OllamaProvider(), model_string.replace("ollama/", "")
    elif model_string.startswith("openai/"):
        return OpenAIProvider(), model_string.replace("openai/", "")
    elif model_string.startswith("hf/"):
        return HuggingFaceProvider(), model_string.replace("hf/", "")
    elif model_string.startswith("or/"):
        return OpenRouterProvider(), model_string.replace("or/", "")
    elif model_string.startswith("gemini/"):
        return GeminiProvider(), model_string.replace("gemini/", "")
    # Default fallback
    return OllamaProvider(), model_string


async def generate_text(model: str, messages: List[dict | Message], **kwargs):
    """Sinh văn bản (non-streaming) từ model chỉ định."""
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
        **kwargs
    )

    return await provider.generate_text(req)
