# Re-export tử src/ — giữ API bên ngoài không đổi
from .src import BaseCompatibleProvider, HuggingFaceProvider, OpenRouterProvider, GeminiProvider

__all__ = ["BaseCompatibleProvider", "HuggingFaceProvider", "OpenRouterProvider", "GeminiProvider"]
