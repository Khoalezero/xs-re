import httpx

res = httpx.post(
    "https://router.huggingface.co/v1/chat/completions",
    headers={
        "Authorization": "Bearer your_hf_token_here",
        "Content-Type": "application/json"
    },
    json={"model": "openai/gpt-oss-120b:groq", "messages": [{"role":"user", "content": "Xin chào! Bạn là ai?"}]},
    timeout=30.0
)
print(res.status_code, res.text)
