"""
Test suite cho packages/model

Kiểm thử các Provider: BaseProvider, OpenAIProvider, OllamaProvider,
HuggingFaceProvider
"""
import pytest
from packages.model.src import (
    BaseProvider, OpenAIProvider, OllamaProvider,
    HuggingFaceProvider
)


class TestBaseProvider:
    """Kiểm thử interface BaseProvider"""

    def test_is_abstract(self):
        """BaseProvider không thể tạo trực tiếp"""
        with pytest.raises(TypeError):
            BaseProvider()  # type: ignore

    def test_openai_is_provider(self):
        p = OpenAIProvider(api_key="test")
        assert isinstance(p, BaseProvider)

    def test_ollama_is_provider(self):
        p = OllamaProvider()
        assert isinstance(p, BaseProvider)


class TestOpenAIProvider:
    """Kiểm thử cấu hình OpenAIProvider"""

    def test_default_base_url(self):
        p = OpenAIProvider(api_key="test-key")
        assert p.base_url == "https://api.openai.com/v1"

    def test_custom_base_url(self):
        p = OpenAIProvider(api_key="test-key", base_url="https://custom.api.com/v1")
        assert p.base_url == "https://custom.api.com/v1"

    def test_api_key_stored(self):
        p = OpenAIProvider(api_key="sk-abc123")
        assert p.api_key == "sk-abc123"


class TestOllamaProvider:
    """Kiểm thử cấu hình OllamaProvider"""

    def test_default_base_url(self):
        p = OllamaProvider()
        assert p.base_url == "http://localhost:11434"

    def test_custom_base_url(self):
        p = OllamaProvider(base_url="http://192.168.1.100:11434")
        assert p.base_url == "http://192.168.1.100:11434"

class TestHuggingFaceProvider:
    """Kiểm thử HuggingFaceProvider (kế thừa OpenAI)"""

    def test_is_openai_provider(self):
        p = HuggingFaceProvider()
        assert isinstance(p, OpenAIProvider)

    def test_default_base_url(self):
        p = HuggingFaceProvider()
        assert "huggingface.co" in p.base_url

    def test_custom_api_key(self):
        p = HuggingFaceProvider(api_key="hf_custom_key")
        assert p.api_key == "hf_custom_key"
