from typing import List, Union
from packages_top.xsfetch import xsfetch


async def embed(model: str, input_text: Union[str, List[str]], **kwargs) -> List[float]:
    """Chuyển đổi văn bản thành vector embedding."""
    if model.startswith("ollama/"):
        clean_model = model.replace("ollama/", "")
        url = "http://localhost:11434/api/embeddings"
        payload = {
            "model": clean_model,
            "prompt": input_text if isinstance(input_text, str) else input_text[0]
        }
        res = await xsfetch.post(url, headers={}, json_data=payload)
        return res.get("embedding", [])

    elif model.startswith("openai/"):
        pass  # TODO: implement OpenAI embeddings

    return []
