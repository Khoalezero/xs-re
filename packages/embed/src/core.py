from typing import List, Union
from packages_top.xsschema import EmbedRequest
from packages.model import HuggingFaceProvider, OpenRouterProvider, GeminiProvider

import os

def _resolve_provider(model_string: str = ""):
    """Xác định Provider (CHỐT DUY NHẤT EMBED_MODEL)"""
    # Lấy duy nhất từ biến môi trường
    model_string = os.getenv("EMBED_MODEL")

    # Đảm bảo luôn có tiền tố hf/
    if model_string and not model_string.startswith("hf/"):
        model_string = f"hf/{model_string}"

    # Luôn trả về HuggingFaceProvider (hoặc provider chứa model chuẩn đó)
    # Ở đây chúng ta chốt dùng HF cho E5-small
    return HuggingFaceProvider(), model_string.replace("hf/", "")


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
