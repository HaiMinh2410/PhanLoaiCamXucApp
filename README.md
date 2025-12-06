# Trợ lý phân loại cảm xúc tiếng Việt

Ứng dụng nhỏ để phân loại cảm xúc (TÍCH CỰC / TRUNG TÍNH / TIÊU CỰC) cho câu tiếng Việt.

## Cây thư mục (phiên bản hiện tại)

```
Trợ lý phân loại cảm xúc/ (root)
├─ app.py                # Streamlit UI (giao diện)
├─ sentiment_model.py    # Tải mô hình và phân tích cảm xúc (xử lý chính)
├─ text_preprocessor.py  # Xử lý viết tắt, thiếu dấu
├─ database.py           # Lưu/đọc lịch sử vào SQLite
├─ tests.py              # Tập test nhanh để kiểm tra đầu ra
├─ requirements.txt      # Phụ thuộc Python (cài bằng pip)
├─ README.md             # Tài liệu bạn đang đọc
├─ sentiments.db         # (tự tạo khi chạy) SQLite DB
├─ .venv/                # (tùy) virtualenv local
└─ __pycache__/          # (tự sinh)
```

> Gợi ý cấu trúc dự án cho phát triển (tùy chọn):

```
Trợ lý phân loại cảm xúc/
├─ src/
│  └─ sentiment_assistant/
│     ├─ __init__.py
│     ├─ app.py
│     ├─ sentiment_model.py
│     └─ database.py
├─ tests/
│  └─ test_sentiment.py
├─ requirements.txt
├─ README.md
└─ .venv/
```

## Kiến trúc & workflow (giao diện vs xử lý)

- **Giao diện (UI)**: `app.py`
  - Dùng Streamlit để nhận câu người dùng, hiển thị kết quả, và liệt kê lịch sử.

- **Xử lý & lưu trữ**:
  - `sentiment_model.py`: tải mô hình `wonrax/phobert-base-vietnamese-sentiment` (Hugging Face) và cung cấp hàm `analyze_sentiment(text)` trả về `(label_vi, raw_label, score)`.
  - `database.py`: khởi tạo DB, lưu bản ghi và đọc lịch sử (SQLite `sentiments.db`).
  - `tests.py`: tập test nhanh gọi `analyze_sentiment` cho một số câu mẫu.

Luồng xử lý khi người dùng phân loại:
1. Người dùng nhập câu trong `app.py` và nhấn `Phân loại cảm xúc`.
2. `app.py` gọi `analyze_sentiment(text)` từ `sentiment_model.py`.
3. Kết quả được hiển thị và `save_sentiment(...)` gọi trong `database.py` để lưu lịch sử.

## Phụ thuộc (Dependencies)

- Python 3.8+ (khuyến nghị)
- `streamlit`
- `transformers`
- `torch` (CPU hoặc GPU, tùy máy)
- `sentencepiece`

File `requirements.txt` ở repo hiện tại chứa các tên gói cơ bản. Để cài `torch` phù hợp (ví dụ CPU hoặc CUDA), dùng hướng dẫn chính thức từ https://pytorch.org.

## Hướng dẫn cài đặt & chạy (Windows PowerShell)

1) Tạo và kích hoạt virtual environment:

```powershell
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force
.\.venv\Scripts\Activate.ps1
```

2) Cài phụ thuộc (từ `requirements.txt`):

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

Nếu bạn muốn cài `torch` CPU wheel nhanh hơn (không cần CUDA):

```powershell
pip install streamlit transformers sentencepiece
pip install --index-url https://download.pytorch.org/whl/cpu torch
```

3) Chạy ứng dụng Streamlit:

```powershell
streamlit run app.py
```

Lần chạy đầu tiên sẽ tải model từ Hugging Face (có thể mất thời gian tùy mạng).

4) (Tùy chọn) Chạy bộ test nhanh:

```powershell
python tests.py
```

## Lỗi thường gặp & hướng khắc phục

- Nếu không thể chạy `Activate.ps1` do policy, đã có lệnh `Set-ExecutionPolicy` ở trên (chỉ áp dụng cho phiên hiện tại).
- Nếu thiếu `sentencepiece`, cài bằng `pip install sentencepiece`.
- Nếu model tải chậm do mạng, có thể cấu hình proxy hoặc tải model trước vào cache Hugging Face.

## Gợi ý tiếp theo

- Muốn tôi chuyển code vào package `src/sentiment_assistant/` để dễ đóng gói không? 
- Muốn tôi chạy `python tests.py` và báo kết quả thực tế (LƯU Ý: tải model lần đầu có thể vài phút)?

---
File README đã được cập nhật — nói tôi nếu bạn muốn thay đổi tên thư mục hoặc thêm ảnh/ ví dụ màn hình.
