"""
AI-Powered E-Commerce Analytics Platform
Main Streamlit Application Entry Point
"""

import streamlit as st
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

st.set_page_config(
    page_title="AI E-Commerce Analytics Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .stApp { background-color: #0E1117; }
    
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .main-header h1 { color: white; margin: 0; font-size: 2.5rem; }
    .main-header p { color: rgba(255,255,255,0.8); margin: 5px 0 0 0; }
    
    .nav-header {
        text-align: center;
        padding: 10px;
        border-bottom: 1px solid #333;
        margin-bottom: 10px;
    }
    .nav-header h2 { color: #FF4B4B; margin: 0; font-size: 1.3rem; }
    
    .module-card {
        padding: 1.5rem;
        background: linear-gradient(135deg, #1E1E1E 0%, #2D2D2D 100%);
        border-radius: 10px;
        border: 1px solid #333;
        text-align: center;
        transition: transform 0.3s;
        margin-bottom: 1rem;
    }
    .module-card:hover {
        transform: translateY(-5px);
        border-color: #667eea;
    }
    .card-emoji { font-size: 3rem; margin-bottom: 0.5rem; }
    .card-title { color: white; font-size: 1.2rem; font-weight: bold; }
    .card-desc { color: #888; font-size: 0.9rem; }
    
    hr { border-color: #333; }
</style>
""", unsafe_allow_html=True)

# App Header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI-Powered E-Commerce Analytics Platform</h1>
    <p>Upload • Analyze • Predict • Ask — All in One Place</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Clean navigation only
st.markdown("""
<div class="nav-header">
    <h2>🧭 Navigation</h2>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigate to",
    ["🏠 Home", "📊 Dashboard", "🗄️ SQL Analytics", "🔮 Forecasting", "🤖 AI Chatbot"],
    label_visibility="collapsed"
)

# ====== HOME PAGE ======
if page == "🏠 Home":
    col1, col2, col3, col4 = st.columns(4)
    
    modules = [
        (col1, "📊", "Analytics Dashboard", "Interactive KPIs, filters, and visualizations"),
        (col2, "🗄️", "SQL Analytics Engine", "Run SQL queries on your data in real-time"),
        (col3, "🔮", "Sales Forecasting", "Predict future sales trends with AI models"),
        (col4, "🤖", "AI Business Chatbot", "Ask questions in plain English about your business")
    ]
    
    for col, emoji, title, desc in modules:
        with col:
            st.markdown(f"""
            <div class="module-card">
                <div class="card-emoji">{emoji}</div>
                <div class="card-title">{title}</div>
                <div class="card-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Quick start - minimal
    st.markdown("### 🚀 Quick Start")
    st.code("streamlit run app/main.py", language="bash")
    
    st.markdown(f"""
    **📊 Dataset:** 5,000+ orders (2022-2024) · 500 customers · 40 products  
    **👈 Select a module from the sidebar to begin**
    """)

# ====== DASHBOARD ======
elif page == "📊 Dashboard":
    from dashboard import show_dashboard
    show_dashboard()

# ====== SQL ANALYTICS ======
elif page == "🗄️ SQL Analytics":
    from database import show_database_ui
    show_database_ui()

# ====== FORECASTING ======
elif page == "🔮 Forecasting":
    from forecast import show_forecast
    show_forecast()

# ====== AI CHATBOT ======
elif page == "🤖 AI Chatbot":
    from chatbot import show_chatbot
    show_chatbot()