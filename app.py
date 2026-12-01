import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises", page_icon="🏢", layout="wide"
)

st.markdown(
    """
    <style>
    /* Full Screen Virtual Building Background */
    .stApp {
        background-image: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.8)), 
                          url("https://images.unsplash.com/photo-1497366216548-37526070297c?q=80&w=2069&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #0b0f19 !important;
        border-right: 1px solid #1e293b;
    }

    /* Center Text Container */
    .hero-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        height: 80vh;
        text-align: center;
        animation: fadeIn 2s ease-in-out;
    }

    .hero-title {
        font-size: 55px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: 2px;
        text-shadow: 0px 4px 15px rgba(0,0,0,0.8);
        margin-bottom: 10px;
    }

    .hero-subtitle {
        font-size: 20px;
        color: #38bdf8;
        letter-spacing: 4px;
        font-weight: 500;
        text-transform: uppercase;
        text-shadow: 0px 2px 10px rgba(0,0,0,0.8);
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

# Sidebar
with st.sidebar:
  st.markdown(
      "<h2 style='text-align: center; color: #38bdf8;'>🏢 VeriFlow</h2>",
      unsafe_allow_html=True,
  )
  st.markdown("---")
  st.subheader("🔑 API Settings")
  gemini_key = st.text_input("Enter Gemini API Key:", type="password")
  if gemini_key:
    st.success("API Key Configured!")
    st.session_state["gemini_key"] = gemini_key
  st.markdown("---")
  st.info("👈 Select a module from the pages above.")

# Main Virtual Building Screen
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-title">Welcome to VeriFlow Enterprises</div>
        <div class="hero-subtitle">Global Misinformation Defense</div>
    </div>
""",
    unsafe_allow_html=True,
)
