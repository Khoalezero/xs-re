# 🧠 AIRI System (Project Context: xs-re) - Bản Toàn Thư

Tài liệu này là "Trí Nhớ Cốt Lõi" của dự án AIRI. Bất kỳ AI nào khi tiếp quản dự án này CẦN đọc kỹ từng dòng để hiểu cấu trúc và các quyết định kỹ thuật đã đưa ra.

---

## 🏗️ 1. Kiến trúc Tổng thể (Architecture)
Hệ thống được thiết kế theo mô hình **Provider-agnostic Pattern** (Đa nhà cung cấp).
- **Core Engine:** Nằm trong `packages/` và `packages_top/`.
- **Top-level Schema:** `packages_top/xsschema/messages.py` định nghĩa các lớp `GenerateRequest`, `EmbedRequest`, v.v... dùng chung cho toàn bộ hệ thống.
- **Fetch Utility:** `packages_top/xsfetch/client.py` sử dụng `httpx` để thực hiện các request bất đồng bộ (Async) tốc độ cao.

---

## 📦 2. Chi tiết các Module (Packages)

### 🤖 `packages/model` (Lớp trừu tượng hóa AI)
Đây là nơi chứa "trình điều khiển" cho các nhà cung cấp AI:
- **`base.py`:** Định nghĩa `BaseProvider` với các hàm trừu tượng `generate_text`, `stream_text`, `embed`.
- **`openai.py`:** Implement chuẩn OpenAI API.
- **`ollama.py`:** Hỗ trợ chạy các model Local qua Ollama.
- **`huggingface.py`:** 
    - **Lưu ý cực kỳ quan trọng:** Sử dụng URL Router mới `https://router.huggingface.co/hf-inference/...` để bypass lỗi **410 Gone** của Serverless Inference cũ. 
    - Model nhúng tốt nhất: `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` hoặc `intfloat/multilingual-e5-large`.
- **`gemini.py`:**
    - **Lưu ý cực kỳ quan trọng:** Google không hỗ trợ chuẩn `/embeddings` của OpenAI. Phải dùng endpoint native `models/{model}:embedContent`. 
    - Phải truyền API Key qua query param `?key={API_KEY}` vì header đôi khi bị Google từ chối.

### ✍️ `packages/generate_text` & `packages/stream_text`
- Chứa logic `_resolve_provider` để tự động chọn đúng Class Provider dựa trên tiền tố model (ví dụ: `hf/`, `gemini/`, `ollama/`).
- Đảm bảo tính nhất quán giữa việc in ra toàn bộ văn bản và in từng chữ (Streaming).

### 🔍 `packages/embed`
- Cổng vào của hệ thống Vector. Biến văn bản thành mảng số thực.
- Đầu ra mặc định: 1024 chiều (với model hf) hoặc 768 chiều (với Gemini).

---

## 🛠️ 3. Quản lý Hệ thống & Test
- **`test_all.py`:** Màn hình điều khiển trung tâm (Dashboard). Cho phép test 3 tính năng chính ngay tại Terminal.
- **`.env`:** Nơi lưu trữ toàn bộ Token bí mật. Tuyệt đối không xóa hay sửa lung tung nếu không muốn AI "mất hụt" kết nối.
- **`.gitignore`:** Đã chặn các file nhạy cảm và thư mục rác như `__pycache__`, `.venv`, `.env`.

---

## 📜 4. Nhật ký Sửa lỗi (Technical Debt & Fixes) - Đọc kỹ!
1. **Lỗi 410 Gone (HuggingFace):** Cổng API cũ `/pipeline/feature-extraction` đã bị khóa cho tài khoản free. Đã sửa bằng cách chuyển sang Hệ thống Router mới (`router.huggingface.co`).
2. **Lỗi 404/401 (Gemini Embed):** Không thể dùng chung Endpoint với Chat. Đã tách logic `embed` riêng cho Gemini trong `gemini.py`.
3. **Lỗi Dimensions:** Cấu trúc dữ liệu trả về của Hugging Face là List đơn, trong khi OpenAI là List lồng. Code đã có logic xử lý `if isinstance(res, list)` để tự thích ứng.

---

## 🚀 5. Lộ trình tiếp theo (Roadmap)
1. **`plast-mem` (Memory):**
   - Triển khai file `memories.json` để lưu vector.
   - Viết thuật toán tính khoảng cách Cosine giữa các mảng số.
   - Tích hợp vào Brain để AI trả lời có ngữ cảnh lịch sử.
2. **`eventa` (Bus):** Dựng hệ thống lắng nghe sự kiện để các module tự nói chuyện với nhau (tự động lưu memory khi chat xong).

---
**Tình trạng hiện tại:** Đã hoàn thiện xong 3 chân kiềng (Làm thơ, Live stream, Quét vector). Hệ thống đã sẵn sàng để "cấy" trí nhớ dài hạn.
