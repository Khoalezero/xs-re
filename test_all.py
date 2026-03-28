import asyncio
import sys
from dotenv import load_dotenv

# Đọc API key từ file .env
load_dotenv()

# Nhập logic chạy test dạng module độc lập (Giữ cho file gốc siêu gọn gàng)
from packages.generate_text.test.tester import run_generate_test
from packages.stream_text.test.tester import run_stream_test
from packages.embed.test.tester import run_embed_test

async def main():
    print("========================================")
    print("BẢNG ĐIỀU KHIỂN TEST ALL AI (AIRI TESTER)")
    print("========================================")
    
    while True:
        print("\nCác chế độ test:")
        print("  1. generate_text (In tất cả chữ 1 lần)")
        print("  2. stream_text (In từng chữ)")
        print("  3. embed (Đúc chữ thành Vector)")
        print("  0. Thoát")
        
        choice = input("\n👉 Nhập lựa chọn của bạn (0/1/2/3): ")
        
        if choice == '1':
            await run_generate_test()
        elif choice == '2':
            await run_stream_test()
        elif choice == '3':
            await run_embed_test()
        elif choice == '0':
            print("Tạm biệt! Hẹn gặp lại.")
            break
        else:
            print("❌ Lựa chọn không hợp lệ. Vui lòng thử lại.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        print("\n\nTạm biệt! Hẹn gặp lại.")
        sys.exit(0)

