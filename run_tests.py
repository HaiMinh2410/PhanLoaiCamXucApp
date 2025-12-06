import sys
import os

# Thêm thư mục gốc vào path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sentiment_engine import sentiment_engine
from text_preprocessor import text_preprocessor

TEST_CASES = [
    # Câu chuẩn
    ("Hôm nay tôi rất vui", "TÍCH CỰC"),
    # Câu viết tắt
    ("Hàng ở đây ko tốt lắm", "TIÊU CỰC"), 
    ("Sp này sài dc phết", "TÍCH CỰC"),
    # Câu không dấu
    ("dich vu te qua", "TIÊU CỰC"),
    ("shop pvu chan, nv thai do", "TIÊU CỰC"), # shop phục vụ chán, nhân viên thái độ
    ("hang dep gia re", "TÍCH CỰC"),
]

def run_tests():
    print("--- KIỂM TRA BỘ TIỀN XỬ LÝ (PREPROCESSOR) ---")
    raw_sample = "shop pvu chan qua, ko bao gio quay lai"
    print(f"Gốc:      {raw_sample}")
    print(f"Xử lý:    {text_preprocessor.process(raw_sample)}")
    print("-" * 30)

    print("\n--- KIỂM TRA MODEL SENTIMENT ---")
    correct = 0
    for text, expected in TEST_CASES:
        pred_vi, _, score = sentiment_engine.analyze(text)
        is_correct = pred_vi == expected
        correct += int(is_correct)
        
        icon = "✅" if is_correct else "❌"
        print(f"{icon} Text: '{text}'")
        print(f"   -> AI hiểu: {text_preprocessor.process(text)}")
        print(f"   -> Kết quả: {pred_vi} ({score:.2f}) | Mong đợi: {expected}")
    
    print(f"\nĐộ chính xác: {correct/len(TEST_CASES)*100:.1f}%")

if __name__ == "__main__":
    run_tests()