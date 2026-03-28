"""
Test suite cho packages/embed
"""
import pytest
from packages.embed.src.core import embed


class TestEmbed:
    """Kiểm thử hàm embed()"""

    def test_embed_returns_coroutine(self):
        """embed() phải trả về coroutine (async function)"""
        import inspect
        result = embed(model="ollama/nomic-embed-text", input_text="test")
        assert inspect.iscoroutine(result)
        # Clean up coroutine để tránh RuntimeWarning
        result.close()

    def test_unsupported_model_returns_empty(self):
        """Model không hỗ trợ trả về list rỗng"""
        import asyncio
        result = asyncio.get_event_loop().run_until_complete(
            embed(model="unknown/model", input_text="test")
        )
        assert result == []
