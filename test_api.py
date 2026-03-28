import asyncio
import sys
from dotenv import load_dotenv

# 1. Kích hoạt lớp giáp bảo mật, đọc key bí mật từ file .env
load_dotenv()

# 2. Nhập thuật toán XSAI (Bộ não) Tốc độ cao - Streaming
from packages.stream_text.src.core import stream_text

async def main():
    print("⏳ Đang kết nối túi khôn Hugging Face (Chế độ Stream)...\n")
    print("🤖 AIRI Trả lời: ", end="", flush=True)
    
    # 3. Ra lệnh cho AI bằng cấu trúc chuẩn luồng (Realtime)
    stream = stream_text(
        model="hf/openai/gpt-oss-120b:groq", 
        messages=[{"role": "user", "content": "Kể 1 câu chuyện hài"}]
    )
    
    # Nhận và in từng từ ngay lập tức khi mạng trả về (Hiệu ứng gõ phím)
    async for chunk in stream:
        print(chunk, end="", flush=True)
        
    print("\n\n✅ (Đã nhận xong dữ liệu!)")

# Chạy hệ thống bất đồng bộ
if __name__ == "__main__":
    asyncio.run(main())
