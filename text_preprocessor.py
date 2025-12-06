import re
import unicodedata

class TextPreprocessor:
    # Từ điển ánh xạ: Từ viết tắt/Teencode/Không dấu -> Tiếng Việt chuẩn
    # Tập trung vào các từ mang sắc thái cảm xúc để tối ưu cho Sentiment Model
    CORRECTION_DICT = {
        # --- Viết tắt & Teencode phổ biến ---
        "ko": "không", "k": "không", "kh": "không", "hok": "không", "hong": "không", "hem": "không",
        "dc": "được", "đc": "được", "dk": "được",
        "nt": "nhắn tin", "ib": "nhắn tin",
        "sp": "sản phẩm",
        "shop": "cửa hàng",
        "nv": "nhân viên",
        "nice": "tốt", "ok": "tốt", "oke": "tốt", "okay": "tốt",
        "vs": "với",
        "j": "gì", "gi": "gì",
        "wa": "quá", "qua": "quá",
        "hcm": "hồ chí minh", "hn": "hà nội",
        "uk": "ừ", "uh": "ừ", "uhm": "ừ",
        "r": "rồi",
        
        # --- Từ không dấu (quan trọng cho cảm xúc) ---
        "tot": "tốt", "toet": "tốt",
        "xau": "xấu",
        "dep": "đẹp",
        "te": "tệ",
        "chan": "chán",
        "thich": "thích",
        "iu": "yêu", "yeu": "yêu",
        "het": "ghét", "ghet": "ghét",
        "buon": "buồn",
        "vui": "vui",
        "uc": "ức", "uc che": "ức chế",
        "tuyet": "tuyệt", "tuyet voi": "tuyệt vời",
    }

    def process(self, text: str) -> str:
        """
        Chuẩn hóa văn bản: Unicode, viết thường, sửa lỗi chính tả/viết tắt.
        """
        if not text:
            return ""

        # 1. Chuyển về Unicode tổ hợp (NFC) để tránh lỗi font
        text = unicodedata.normalize("NFC", text)
        
        # 2. Chuyển về chữ thường để map với từ điển
        text = text.lower()

        # 3. Thay thế từ viết tắt/không dấu dựa trên từ điển
        # Dùng regex \b để chỉ thay thế từ đứng riêng lẻ (tránh thay "k" trong "10k")
        for word, replacement in self.CORRECTION_DICT.items():
            pattern = r'\b' + re.escape(word) + r'\b'
            text = re.sub(pattern, replacement, text)

        # 4. Xóa khoảng trắng thừa
        text = re.sub(r'\s+', ' ', text).strip()

        return text

# Singleton instance
text_preprocessor = TextPreprocessor()