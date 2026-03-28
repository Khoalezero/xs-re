"""
Test suite cho packages/stream_text
"""
import pytest
from packages.stream_text.src.core import stream_text


class TestStreamText:
    """Kiểm thử hàm stream_text()"""

    def test_stream_text_is_async_generator(self):
        """stream_text phải trả về async generator"""
        import inspect
        result = stream_text(
            model="ollama/llama3",
            messages=[{"role": "user", "content": "hello"}]
        )
        assert inspect.isasyncgen(result)

    def test_stream_text_hf_model(self):
        """stream_text chấp nhận model HuggingFace"""
        import inspect
        result = stream_text(
            model="hf/openai/gpt-oss-120b:groq",
            messages=[{"role": "user", "content": "hello"}]
        )
        assert inspect.isasyncgen(result)
