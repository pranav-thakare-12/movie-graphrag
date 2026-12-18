import streamlit as st


def apply_style():
    st.markdown("""
    <style>
    .hero {
        background: linear-gradient(135deg, #E50914, #3a0d12);
        padding: 24px;
        border-radius: 16px;
        margin-bottom: 20px;
        color: white;
    }
    .hero h1 {color: white; margin: 0; padding: 0; font-size: 2rem;}
    .hero p {margin: 8px 0 0 0;}
    [data-testid="stChatMessage"] {
        background: #1C1F26;
        border-radius: 14px;
        padding: 14px;
    }
    </style>
    <div class="hero">
        <h1>🎬 Movie Intelligence Assistant</h1>
        <p>Ask about directors, release years, genres and storylines</p>
    </div>
    """, unsafe_allow_html=True)

