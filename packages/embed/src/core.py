from typing import List, Union
from packages_top.xsschema import EmbedRequest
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


async def embed(model: str, input_text: Union[str, List[str]], **kwargs) -> List[float]:
    """Chuyển đổi văn bản thành vector embedding."""
    provider, clean_model = _resolve_provider(model)

    # Nếu input_text là 1 list, hiện tại ta lấy phần tử đầu tiên (có thể mở rộng batching sau)
    safe_input = input_text if isinstance(input_text, str) else input_text[0]

    req = EmbedRequest(
        model=clean_model,
        input=safe_input,
        options=kwargs
    )

    response = await provider.embed(req)
    return response.embedding
