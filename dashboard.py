import streamlit as st
import time
from sentiment_engine import sentiment_engine
from repository import history_repo
from styles import APP_STYLE

def render_result_card(label: str, raw_label: str, confidence: float):
    """Hiển thị card kết quả."""
    color_hex = "#CFCFCF"  # NEU
    emoji = "😐"
    
    if raw_label == "POS":
        color_hex = "#3A6EA5"
        emoji = "😊"
    elif raw_label == "NEG":
        color_hex = "#FF9F6E"
        emoji = "😔"

    html_content = f"""
    <div class="result-card">
        <div style="font-size: 3rem; margin-bottom: 10px;">{emoji}</div>
        <div class="result-label" style="color: {color_hex};">
            {label}
        </div>
        <div class="result-score">
            Độ tin cậy: {confidence * 100:.1f}%
        </div>
    </div>
    """
    st.markdown(html_content, unsafe_allow_html=True)

def render_history_list():
    """Hiển thị danh sách lịch sử."""
    st.markdown('<div class="history-container"><div class="history-header">📅 Lịch sử gần đây</div>', unsafe_allow_html=True)

    records = history_repo.fetch_recent_records(limit=10)

    if records:
        for text, sentiment, score, timestamp in records:
            border_class = "border-neu"
            text_color = "#CFCFCF"
            
            if sentiment == "TÍCH CỰC":
                border_class = "border-pos"
                text_color = "#3A6EA5"
            elif sentiment == "TIÊU CỰC":
                border_class = "border-neg"
                text_color = "#FF9F6E"

            item_html = f"""
            <div class="history-item {border_class}">
                <div class="history-meta">
                    <span>{timestamp}</span>
                    <span style="color: {text_color}; font-weight: bold;">{sentiment} ({score:.2f})</span>
                </div>
                <div class="history-text">{text}</div>
            </div>
            """
            st.markdown(item_html, unsafe_allow_html=True)
    else:
        st.markdown('<p style="color: #666; font-style: italic;">Chưa có dữ liệu lịch sử.</p>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

def render_dashboard():
    st.set_page_config(
        page_title="Trợ lý phân loại cảm xúc AI",
        page_icon="🤖",
        layout="centered"
    )

    # Khởi tạo DB
    history_repo.initialize_database()

    # Apply CSS
    st.markdown(APP_STYLE, unsafe_allow_html=True)

    # Header
    st.markdown('<div class="main-title">Trợ lý phân loại cảm xúc</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Nhập câu tiếng Việt để AI phân tích sắc thái: Tích cực, Tiêu cực hoặc Trung tính.</div>', unsafe_allow_html=True)

    # Input Area
    with st.container():
        input_text = st.text_area(
            label="NHẬP CÂU CẦN PHÂN TÍCH", 
            height=140, 
            placeholder="Ví dụ: Dịch vụ hôm nay tuyệt vời quá, nhưng món ăn hơi nguội..."
        )

        col1, col2 = st.columns([1, 1])
        with col1:
            classify_btn = st.button("Phân loại ngay", type="primary", use_container_width=True)
        with col2:
            clear_btn = st.button("Làm mới", type="secondary", use_container_width=True)

    # Logic xử lý
    if clear_btn:
        st.rerun()

    if classify_btn:
        if not input_text or len(input_text.strip()) < 5:
            st.warning("⚠️ Câu quá ngắn! Vui lòng nhập ít nhất 5 ký tự để AI hiểu được ngữ cảnh.")
        else:
            with st.spinner("AI đang suy nghĩ..."):
                # Delay nhỏ cho trải nghiệm UX
                time.sleep(0.3) 
                
                # Gọi service
                label_vi, label_raw, score = sentiment_engine.analyze(input_text.strip())
                
                # Lưu vào repository
                history_repo.add_record(input_text.strip(), label_vi, score)
            
            # Hiển thị kết quả
            render_result_card(label_vi, label_raw, score)

    # Hiển thị lịch sử
    render_history_list()