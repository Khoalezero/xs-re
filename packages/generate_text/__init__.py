# Re-export từ src/ — giữ API bên ngoài không đổi
from .src import generate_text, _resolve_provider

__all__ = ["generate_text", "_resolve_provider"]
