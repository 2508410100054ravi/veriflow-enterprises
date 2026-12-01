import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR CORPORATE LOOK ---
st.markdown(
    """
    <style>
    /* 1. Background Image: Modern Glass Corporate Building */
    .stApp {
        background-image: linear-gradient(rgba(10, 15, 30, 0.7), rgba(10, 15, 30, 0.9)), 
                          url("https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?q=80&w=2070&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* 2. Sidebar Styling: Make it visible and professional */
    [data-testid="stSidebar"] {
        background-color: #f8fafc !important; /* Light grey/white */
        border-right: 2px solid #e2e8f0;
    }
    
    /* Sidebar Text Color */
    [data-testid="stSidebar"] * {
        color: #0f172a !important; 
    }

    /* 3. Center Text Animation & Styling */
    .hero-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        height: 75vh;
        text-align: center;
        animation: fadeIn 1.5s ease-in-out;
    }

    .hero-title {
        font-size: 65px;
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 2px;
        text-shadow: 0px 4px 20px rgba(0, 0, 0, 0.9);
        margin-bottom: 0px;
        font-family: 'Helvetica Neue', sans-serif;
    }

    .hero-subtitle {
        font-size: 22px;
        color: #38bdf8;
        letter-spacing: 6px;
        font-weight: 600;
        text-transform: uppercase;
        text-shadow: 0px 4px 10px rgba(0, 0, 0, 0.8);
        margin-top: 10px;
    }

    /* Smooth Fade-in Animation */
    @keyframes fadeIn {
        0% { opacity: 0; transform: scale(0.95); }
        100% { opacity: 1; transform: scale(1); }
    }
    </style>
""",
    unsafe_allow_html=True,
)

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
  st.markdown(
      "<h2 style='text-align: center; color: #0f172a;'>🏢 VeriFlow Inc.</h2>",
      unsafe_allow_html=True,
  )
  st.markdown(
      "<p style='text-align: center; font-size: 12px; color:"
      " #64748b;'>Enterprise Suite</p>",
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
