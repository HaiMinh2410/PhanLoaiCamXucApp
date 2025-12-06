APP_STYLE = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

    /* --- GLOBAL SETTINGS --- */
    .stApp {
        background-color: #1A1A1A;
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, p, div, label, span {
        color: #E6E6E6;
    }

    header {visibility: hidden;}
    
    /* --- TYPOGRAPHY --- */
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: #E6E6E6;
    }
    .sub-title {
        font-size: 1rem;
        color: #CFCFCF;
        margin-bottom: 2rem;
        font-weight: 400;
    }

    /* --- INPUT CARD --- */
    .stTextArea textarea {
        background-color: #242424 !important;
        color: #E6E6E6 !important;
        border: 1px solid #3A6EA5 !important;
        border-radius: 12px !important;
        padding: 15px !important;
        font-size: 16px !important;
        transition: all 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border-color: #FF9F6E !important;
        box-shadow: 0 0 10px rgba(58, 110, 165, 0.3) !important;
    }
    
    /* --- BUTTONS --- */
    div.stButton > button {
        width: 100%;
        border-radius: 24px !important;
        padding: 0.6rem 1rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }

    /* Primary Button */
    div.row-widget.stButton > button[kind="primary"] {
        background-color: #FF9F6E !important;
        color: #1A1A1A !important;
        border: none !important;
    }
    div.row-widget.stButton > button[kind="primary"]:hover {
        background-color: #FFB88F !important;
        box-shadow: 0 4px 12px rgba(255, 159, 110, 0.3);
    }

    /* Secondary Button */
    div.row-widget.stButton > button[kind="secondary"] {
        background-color: transparent !important;
        color: #3A6EA5 !important;
        border: 1px solid #3A6EA5 !important;
    }
    div.row-widget.stButton > button[kind="secondary"]:hover {
        background-color: rgba(58, 110, 165, 0.1) !important;
        color: #E6E6E6 !important;
    }

    /* --- RESULT CARD --- */
    .result-card {
        background-color: #242424;
        border-radius: 16px;
        padding: 24px;
        margin-top: 20px;
        margin-bottom: 30px;
        border: 1px solid rgba(255,255,255,0.05);
        text-align: center;
        animation: fadeIn 0.5s ease-in-out;
    }
    
    @keyframes fadeIn {
        0% { opacity: 0; transform: translateY(10px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    .result-label {
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    
    .result-score {
        font-size: 0.9rem;
        color: #CFCFCF;
        font-family: monospace;
    }

    /* --- HISTORY SECTION --- */
    .history-container {
        margin-top: 30px;
    }
    .history-header {
        font-size: 1.1rem;
        font-weight: 600;
        color: #E6E6E6;
        margin-bottom: 15px;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        padding-bottom: 10px;
    }
    
    .history-item {
        background-color: #242424;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 10px;
        border-left: 3px solid transparent;
        transition: transform 0.2s;
    }
    .history-item:hover {
        transform: translateX(4px);
        background-color: #2a2a2a;
    }
    
    .history-meta {
        font-size: 0.75rem;
        color: #888;
        display: flex;
        justify-content: space-between;
        margin-bottom: 4px;
    }
    
    /* Sentiment Colors */
    .border-pos { border-left-color: #3A6EA5 !important; }
    .border-neg { border-left-color: #FF9F6E !important; }
    .border-neu { border-left-color: #CFCFCF !important; }
</style>
"""