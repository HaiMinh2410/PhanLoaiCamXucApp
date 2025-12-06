from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
from text_preprocessor import text_preprocessor  # <--- Import mới

class SentimentEngine:
    MODEL_NAME = "wonrax/phobert-base-vietnamese-sentiment"
    
    LABEL_MAPPING = {
        "POS": "TÍCH CỰC",
        "NEG": "TIÊU CỰC",
        "NEU": "TRUNG TÍNH",
    }

    def __init__(self):
        self._classifier = None

    def _load_model(self):
        if self._classifier is None:
            # Tokenizer và Model
            tokenizer = AutoTokenizer.from_pretrained(self.MODEL_NAME)
            model = AutoModelForSequenceClassification.from_pretrained(self.MODEL_NAME)
            self._classifier = pipeline(
                "sentiment-analysis",
                model=model,
                tokenizer=tokenizer,
                return_all_scores=False,
            )

    def analyze(self, raw_text: str):
        """
        Phân tích cảm xúc văn bản (có xử lý tiền trạm).
        """
        self._load_model()
        
        # --- BƯỚC XỬ LÝ MỚI ---
        # Chuẩn hóa văn bản trước khi đưa vào model
        clean_text = text_preprocessor.process(raw_text)
        # ----------------------

        # Nếu sau khi lọc mà chuỗi rỗng (ví dụ input toàn icon), dùng lại text gốc
        input_text = clean_text if clean_text else raw_text

        result = self._classifier(input_text)[0]
        
        original_label = result["label"]
        confidence_score = float(result["score"])
        vietnamese_label = self.LABEL_MAPPING.get(original_label, original_label)
        
        # Trả về thêm clean_text để debug nếu cần (hoặc hiển thị lại cho user xem AI hiểu gì)
        return vietnamese_label, original_label, confidence_score

sentiment_engine = SentimentEngine()