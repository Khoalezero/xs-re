import asyncio
from dotenv import load_dotenv
load_dotenv()  # Đọc file .env trước khi khởi tạo bất kỳ thứ gì

from packages_top.xs_re import generate_text, stream_text, embed
from packages_top.xsfetch import xsfetch

async def main():
    print("=== DỰ ÁN XS-RE (Bản clone Python của xsAI) ===\n")

    # 1. Sinh văn bản thông thường (Non-stream)
    print("1. Đang gọi generate_text (Đợi chút nhé)...\n")
    try:
        res = await generate_text(
            model="hf/openai/gpt-oss-120b", 
            messages=[{"role": "user", "content": "Xin chào, bạn là ai?"}],
            temperature=0.7
        )
        print("Kết quả:")
        print(res.text)
        print(f"\n[Usage]: {res.usage}")
    except Exception as e:
        print(f"Lỗi: {e}")

    print("\n" + "="*50 + "\n")

    # 2. Sinh văn bản kiểu Stream (Gõ từng chữ)
    print("2. Đang gọi stream_text (in từng chữ)...\n")
    try:
        async for chunk in stream_text(
            model="hf/openai/gpt-oss-120b", 
            messages=[{"role": "user", "content": "Hãy kể 1 câu chuyện vui cực ngắn."}]
        ):
            print(chunk, end="", flush=True)
        print("\n\n(Hoàn tất stream!)")
    except Exception as e:
        print(f"Lỗi Stream: {e}")
        
    print("\n" + "="*50 + "\n")

    # 3. Chuyển đổi văn bản thành Vector (Embed)
    print("3. Đang gọi embed (chuyển đổi Vector)...\n")
    try:
        vector = await embed(
            model="ollama/nomic-embed-text",
            input_text="Lập trình Python rất thú vị!"
        )
        print(f"Mảng Vector dài {len(vector)} chiều. 5 giá trị đầu tiên: {vector[:5]}")
    except Exception as e:
        print(f"Lỗi Embed: {e}")
        
    # Đóng kết nối HTTP để giải phóng bộ nhớ
    await xsfetch.close()

if __name__ == "__main__":
    asyncio.run(main())
