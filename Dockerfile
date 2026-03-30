# Sử dụng Python 3.10 phiên bản rút gọn để giảm dung lượng ảnh
FROM python:3.10-slim

# Thiết lập thư mục làm việc trong container
WORKDIR /app

# Copy tệp yêu cầu thư viện vào trước để tận dụng cache của Docker
COPY requirements.txt .

# Cài đặt các thư viện cần thiết
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ mã nguồn của dự án vào container
COPY . .

# Thiết lập đường dẫn Python để tìm thấy các gói trong packages và packages_top
ENV PYTHONPATH=/app

# Thông báo cổng mà ứng dụng sẽ chạy (Hugging Face Spaces mặc định dùng 7860)
EXPOSE 7860

# Chạy server thông qua file server.py trực tiếp
CMD ["python", "server.py"]
