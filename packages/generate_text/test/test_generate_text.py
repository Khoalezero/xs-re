"""
Test suite cho packages/generate_text

Kiểm thử hàm generate_text() và _resolve_provider()
"""
import pytest
from packages.model.src import OllamaProvider, OpenAIProvider, HuggingFaceProvider
from packages.generate_text.src.core import _resolve_provider


class TestResolveProvider:
    """Kiểm thử logic phân tích tiền tố model"""

    def test_ollama_prefix(self):
        provider, model = _resolve_provider("ollama/llama3")
        assert isinstance(provider, OllamaProvider)
        assert model == "llama3"

    def test_openai_prefix(self):
        provider, model = _resolve_provider("openai/gpt-4o")
        assert isinstance(provider, OpenAIProvider)
        assert model == "gpt-4o"

    def test_hf_prefix(self):
        provider, model = _resolve_provider("hf/openai/gpt-oss-120b:groq")
        assert isinstance(provider, HuggingFaceProvider)
        assert model == "openai/gpt-oss-120b:groq"

    def test_no_prefix_defaults_to_ollama(self):
        provider, model = _resolve_provider("llama3")
        assert isinstance(provider, OllamaProvider)
        assert model == "llama3"

    def test_model_name_preserved(self):
        """Tên model phức tạp không bị biến dạng"""
        _, model = _resolve_provider("hf/mistralai/Mistral-7B-Instruct-v0.2")
        assert model == "mistralai/Mistral-7B-Instruct-v0.2"
