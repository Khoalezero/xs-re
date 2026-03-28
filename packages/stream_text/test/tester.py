import os
from packages.stream_text.src.core import stream_text

def _get_model(env_key, prefix, default):
    m = os.getenv(env_key, default)
    # Tự động gắn tiền tố (VD: 'hf/') nếu user quên chưa gõ
    return m if m.startswith(f"{prefix}/") else f"{prefix}/{m}"

def choose_model():
    models = []
    
    # 🌟 Ưu tiên nạp thẳng model từ file .env (nếu bạn có cài đặt)
    env_model = os.getenv("MODEL")
    if env_model:
        models.append(("Từ file .env", env_model))
        
    if os.getenv("OLLAMA_HOST") or os.getenv("OLLAMA_MODEL"): 
        models.append(("Ollama (Local)", _get_model("OLLAMA_MODEL", "ollama", "llama3")))
        
    if os.getenv("HF_TOKEN"): models.append(("HuggingFace", _get_model("HF_MODEL", "hf", "openai/gpt-oss-120b:groq")))
    if os.getenv("OPENAI_API_KEY"): models.append(("OpenAI", _get_model("OPENAI_MODEL", "openai", "gpt-4o")))
    if os.getenv("GEMINI_API_KEY"): models.append(("Gemini", _get_model("GEMINI_MODEL", "gemini", "gemini-1.5-pro")))
    if os.getenv("OPENROUTER_API_KEY"): models.append(("OpenRouter", _get_model("OPENROUTER_MODEL", "openrouter", "anthropic/claude-3-haiku")))
        
    print("\n🤖 [CHỌN MODEL TỪ API KEY ĐANG CÓ]")
    for i, (n, m) in enumerate(models):
        # Ẩn tiền tố (vd hf/) khi in ra hiển thị
        display_m = m.split("/", 1)[-1] if "/" in m else m
        print(f"  {i+1}. {n:<15} -> {display_m}")
    
    while True:
        choice = input("\n👉 Bạn chọn số mấy? (Mặc định 1): ").strip()
        if not choice: return models[0][1]
        if choice.isdigit() and 1 <= int(choice) <= len(models):
            return models[int(choice)-1][1]
        print("❌ Lỗi: Chọn số không đúng!")


async def run_stream_test():
    """Trình chạy thử nghiệm tương tác cho stream_text"""
    print("\n" + "="*40)
    print("🌊 [2] CHẾ ĐỘ STREAM (In từng chữ)")
    
    model_name = choose_model()
    
    print(f"\n✅ Đã chọn Model: {model_name}")
    print("💡 (Mẹo: Gõ '0' hoặc 'thoat' để quay lại Menu chính)")
    
    while True:
        prompt = input("\nNhập câu hỏi: ").strip()
        
        if prompt in ['0', 'thoat', 'exit', 'quit']:
            break
            
        if not prompt:
            print("❌ Câu hỏi không được để trống!")
            continue
            
        print(f"⏳ AI ({model_name}) đang kết nối...\n")
        print("🤖 AIRI Trả lời: ", end="", flush=True)
        
        try:
            stream = stream_text(
                model=model_name, 
                messages=[{"role": "user", "content": prompt}]
            )
            
            async for chunk in stream:
                print(chunk, end="", flush=True)
            print() # Xuống dòng khi text chạy xong
        except Exception as e:
            print(f"\n❌ Lỗi hệ thống: {e}")
