import time
import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR HIGH-TECH CYBER LOOK ---
st.markdown(
    """
    <style>
    /* 1. Background Image: Futuristic Server Room */
    .stApp {
        background-image: linear-gradient(rgba(5, 10, 20, 0.75), rgba(5, 10, 20, 0.9)), 
                          url("https://images.unsplash.com/photo-1558494949-ef010cbdcc31?q=80&w=2034&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* 2. Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #0b1120 !important; /* Dark Blue/Black */
        border-right: 1px solid #1e293b;
    }
    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important; 
    }

    /* 3. Main Hero Text Styling (Glowing Effect) */
    .hero-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        height: 60vh;
        text-align: center;
    }

    .hero-title {
        font-size: 75px;
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 3px;
        text-shadow: 0px 0px 20px rgba(56, 189, 248, 0.8), 0px 0px 40px rgba(56, 189, 248, 0.4);
        margin-bottom: 0px;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        animation: pulse 3s infinite alternate;
    }

    .hero-subtitle {
        font-size: 24px;
        color: #38bdf8;
        letter-spacing: 8px;
        font-weight: 700;
        text-transform: uppercase;
        text-shadow: 0px 0px 15px rgba(56, 189, 248, 0.6);
        margin-top: 10px;
    }

    /* 4. Status Cards (Glassmorphism Effect) */
    .status-card {
        background: rgba(30, 41, 59, 0.6);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: transform 0.3s ease;
        animation: slideUp 1s ease-out;
    }
    .status-card:hover {
        transform: translateY(-5px);
        border-color: #38bdf8;
    }
    .status-card h3 { margin: 0; font-size: 28px; color: #10b981; }
    .status-card p { margin: 5px 0 0 0; color: #94a3b8; font-size: 14px; text-transform: uppercase; letter-spacing: 1px;}

    /* Animations */
    @keyframes pulse {
        0% { text-shadow: 0px 0px 10px rgba(56, 189, 248, 0.5); }
        100% { text-shadow: 0px 0px 30px rgba(56, 189, 248, 1), 0px 0px 50px rgba(56, 189, 248, 0.6); }
    }
    @keyframes slideUp {
        0% { opacity: 0; transform: translateY(50px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    /* Hide Streamlit default header */
    header {visibility: hidden;}
    </style>
""",
    unsafe_allow_html=True,
)

# --- SIDEBAR ---
with st.sidebar:
  st.markdown(
      "<h1 style='text-align: center; color: #38bdf8 !important;"
      " text-shadow: 0px 0px 10px rgba(56,189,248,0.5);'>🌐 VeriFlow</h1>",
      unsafe_allow_html=True,
  )
  st.markdown(
      "<p style='text-align: center; font-size: 12px; color: #94a3b8"
      " !important;'>Enterprise Intelligence</p>",
      unsafe_allow_html=True,
  )
  st.markdown("---")

  st.subheader("🔑 API Settings")
  gemini_key = st.text_input("Enter Gemini API Key:", type="password")
  if gemini_key:
    st.success("API Key Configured!")
    st.session_state["gemini_key"] = gemini_key

  st.markdown("---")
  st.info("👈 Select a module from the pages above to begin.")

# --- MAIN HERO SECTION ---
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-title">Welcome to VeriFlow</div>
        <div class="hero-subtitle">Global Misinformation Defense</div>
    </div>
""",
    unsafe_allow_html=True,
)

# --- GLASSMORPHISM STATUS CARDS ---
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
        <h3 style="color: #38bdf8;">45.2K+</h3>
        <p>Articles Scanned Today</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

with col2:
  st.markdown(
      """
    <div class="status-card">
        <h3 style="color: #ef4444;">12.4K+</h3>
        <p>Fake News Blocked</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

with col3:
  st.markdown(
      """
    <div class="status-card">
        <h3 style="color: #10b981;">99.9%</h3>
        <p>AI Server Uptime</p>
    </div>
    """,
      unsafe_allow_html=True,
  )
