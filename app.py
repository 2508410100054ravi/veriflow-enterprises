import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR 3D ANIMATED CYBER GLOBE EFFECT ---
st.markdown(
    """
    <style>
    /* 1. Base Background */
    .stApp {
        background: radial-gradient(circle at center, #0a1128 0%, #000000 100%);
        background-attachment: fixed;
        overflow: hidden;
    }

    /* 2. The Animated Globe Container */
    .globe-container {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 600px;
        height: 600px;
        z-index: -1;
        opacity: 0.4;
    }

    /* 3. The Rotating Rings (Data flow effect) */
    .ring {
        position: absolute;
        border-radius: 50%;
        border: 2px solid rgba(56, 189, 248, 0.3);
        box-shadow: 0 0 20px rgba(56, 189, 248, 0.5), inset 0 0 20px rgba(56, 189, 248, 0.3);
    }

    .ring:nth-child(1) {
        width: 100%; height: 100%;
        animation: spin 20s linear infinite;
        border-top: 2px solid #38bdf8;
        border-left: 2px solid #38bdf8;
    }

    .ring:nth-child(2) {
        width: 80%; height: 80%;
        top: 10%; left: 10%;
        animation: spin-reverse 15s linear infinite;
        border-bottom: 2px solid #818cf8;
        border-right: 2px solid #818cf8;
    }

    .ring:nth-child(3) {
        width: 60%; height: 60%;
        top: 20%; left: 20%;
        animation: spin 10s linear infinite;
        border-top: 2px solid #10b981;
        border-right: 2px solid #10b981;
    }

    /* 4. Hero Text (Neon Glow) */
    .hero-container {
        position: relative;
        z-index: 10;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        height: 70vh;
        text-align: center;
        margin-top: 50px;
    }

    .hero-title {
        font-size: 80px;
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 2px;
        text-transform: uppercase;
        font-family: 'Arial Black', sans-serif;
        text-shadow: 
            0 0 10px #fff,
            0 0 20px #38bdf8,
            0 0 40px #38bdf8,
            0 0 80px #38bdf8;
        animation: neon-pulse 2s infinite alternate;
    }

    .hero-subtitle {
        font-size: 20px;
        color: #e2e8f0;
        letter-spacing: 12px;
        font-weight: 500;
        text-transform: uppercase;
        margin-top: 10px;
        text-shadow: 0 0 10px rgba(255,255,255,0.5);
    }

    /* 5. Glassmorphism Cards */
    .status-card {
        background: rgba(15, 23, 42, 0.7);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(56, 189, 248, 0.3);
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 0 20px rgba(0,0,0,0.5);
        transition: all 0.3s ease;
    }
    .status-card:hover {
        transform: translateY(-5px) scale(1.02);
        border-color: #38bdf8;
        box-shadow: 0 0 30px rgba(56, 189, 248, 0.4);
    }

    /* Animations */
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    @keyframes spin-reverse {
        0% { transform: rotate(360deg); }
        100% { transform: rotate(0deg); }
    }
    @keyframes neon-pulse {
        0% { text-shadow: 0 0 10px #fff, 0 0 20px #38bdf8, 0 0 40px #38bdf8; }
        100% { text-shadow: 0 0 20px #fff, 0 0 40px #38bdf8, 0 0 80px #38bdf8, 0 0 100px #38bdf8; }
    }

    /* Hide Header */
    header {visibility: hidden;}
    </style>

    <!-- 3D Rotating Rings in Background -->
    <div class="globe-container">
        <div class="ring"></div>
        <div class="ring"></div>
        <div class="ring"></div>
    </div>
""",
    unsafe_allow_html=True,
)

# --- SIDEBAR ---
with st.sidebar:
  st.markdown(
      "<h1 style='text-align: center; color: #38bdf8; text-shadow: 0 0 10px"
      " #38bdf8;'>🌐 VeriFlow</h1>",
      unsafe_allow_html=True,
  )
  st.markdown(
      "<p style='text-align: center; font-size: 12px; color: #94a3b8;'>Global"
      " Defense Grid</p>",
      unsafe_allow_html=True,
  )
  st.markdown("---")

  st.subheader("🔑 API Settings")
  gemini_key = st.text_input("Enter Gemini API Key:", type="password")
  if gemini_key:
    st.success("API Key Configured!")
    st.session_state["gemini_key"] = gemini_key

  st.markdown("---")
  st.info("👈 Navigate through the modules above.")

# --- MAIN HERO SECTION ---
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-title">Welcome to<br>VeriFlow</div>
        <div class="hero-subtitle">Global Misinformation Defense</div>
    </div>
""",
    unsafe_allow_html=True,
)

# --- STATUS CARDS ---
st.markdown(
    "<h4 style='text-align: center; color: #94a3b8; letter-spacing: 2px;"
    " margin-bottom: 20px;'>LIVE NETWORK STATUS</h4>",
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)

with col1:
  st.markdown(
      """
    <div class="status-card">
        <h3 style="color: #38bdf8; font-size: 32px; margin:0;">45.2K+</h3>
        <p style="color: #94a3b8; margin-top: 5px;">Articles Scanned</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

with col2:
  st.markdown(
      """
    <div class="status-card">
        <h3 style="color: #ef4444; font-size: 32px; margin:0;">12.4K+</h3>
        <p style="color: #94a3b8; margin-top: 5px;">Fake News Blocked</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

with col3:
  st.markdown(
      """
    <div class="status-card">
        <h3 style="color: #10b981; font-size: 32px; margin:0;">99.9%</h3>
        <p style="color: #94a3b8; margin-top: 5px;">Server Uptime</p>
    </div>
    """,
      unsafe_allow_html=True,
  )
