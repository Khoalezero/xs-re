import os
from packages.embed.src.core import embed

def _get_model(env_key, prefix, default):
    m = os.getenv(env_key, default)
    # Tự động gắn tiền tố (VD: 'hf/') nếu user quên chưa gõ
    return m if m.startswith(f"{prefix}/") else f"{prefix}/{m}"

def choose_model():
    models = []
    
    # 🌟 Ưu tiên nạp thẳng model từ file .env
    env_model = os.getenv("EMBED_MODEL")
    if env_model:
        models.append(("Từ file .env", env_model))
        
    if os.getenv("OLLAMA_HOST") or os.getenv("OLLAMA_MODEL"): 
        models.append(("Ollama (Local)", _get_model("OLLAMA_EMBED_MODEL", "ollama", "nomic-embed-text")))
        
    if os.getenv("HF_TOKEN"): models.append(("HuggingFace", _get_model("HF_EMBED_MODEL", "hf", "BAAI/bge-m3")))
    if os.getenv("OPENAI_API_KEY"): models.append(("OpenAI", _get_model("OPENAI_EMBED_MODEL", "openai", "text-embedding-3-small")))
    if os.getenv("GEMINI_API_KEY"): models.append(("Gemini", _get_model("GEMINI_EMBED_MODEL", "gemini", "text-embedding-004")))
        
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


async def run_embed_test():
    """Trình chạy thử nghiệm tương tác cho embed"""
    print("\n" + "="*40)
    print("🧠 [3] CHẾ ĐỘ EMBED (Đúc chữ thành Vector RAG)")
    
    model_name = choose_model()
    
    print(f"\n✅ Đã chọn Model: {model_name}")
    print("💡 (Mẹo: Gõ '0' hoặc 'thoat' để quay lại Menu chính)")
    
    while True:
        prompt = input("\nNhập câu văn cần quét: ").strip()
        
        if prompt in ['0', 'thoat', 'exit', 'quit']:
            break
            
        if not prompt:
            print("❌ Câu văn không được để trống!")
            continue
            
        print(f"⏳ Máy quét ({model_name}) đang đúc Vector...")
        
        try:
            vector = await embed(
                model=model_name, 
                input_text=prompt
            )
            print("\n🤖 Kết quả Embed Vector:")
            print(f"- Số chiều (Dimensions): {len(vector)}")
            print(f"- 5 con số đầu tiên: {vector[:5]} ...")
        except Exception as e:
            print(f"\n❌ Lỗi hệ thống: {e}")
