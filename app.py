import base64
import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --- Function to load local image as base64 ---
def get_base64_of_bin_file(bin_file):
  try:
    with open(bin_file, "rb") as f:
      data = f.read()
    return base64.b64encode(data).decode()
  except Exception:
    return ""


# Yahan apni image ka naam daalna (agar tumne upload ki hai toh)
# Agar upload nahi ki, toh yeh default image use karega
earth_b64 = get_base64_of_bin_file("earth.png")
if earth_b64:
  earth_src = f"data:image/png;base64,{earth_b64}"
else:
  earth_src = "https://upload.wikimedia.org/wikipedia/commons/thumb/2/22/Earth_Western_Hemisphere_transparent_background.png/600px-Earth_Western_Hemisphere_transparent_background.png"

# --- CUSTOM CSS FOR 3D ANIMATED EARTH & TEXT ---
st.markdown(
    f"""
    <style>
    /* 1. Deep Space Background */
    .stApp {{
        background: radial-gradient(circle at center, #0b132b 0%, #000000 100%);
        overflow: hidden;
    }}

    /* 2. The 3D Earth Container */
    .earth-container {{
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 500px;
        height: 500px;
        z-index: 1;
        opacity: 0.85;
        /* Ghoomne (Rotate) ka animation */
        animation: spin-earth 60s linear infinite; 
    }}

    /* Earth Image */
    .earth-img {{
        width: 100%;
        height: 100%;
        border-radius: 50%;
        box-shadow: 0 0 50px rgba(56, 189, 248, 0.6), inset 0 0 50px rgba(0,0,0,0.8);
    }}

    /* 3. Rotating Data Rings (Glowing Lines) */
    .ring {{
        position: absolute;
        top: 50%;
        left: 50%;
        border-radius: 50%;
        border: 2px solid rgba(56, 189, 248, 0.4);
        box-shadow: 0 0 20px rgba(56, 189, 248, 0.5);
        z-index: 2;
        transform: translate(-50%, -50%) rotate(75deg);
    }}

    .ring:nth-child(1) {{ width: 600px; height: 600px; animation: spin-ring 10s linear infinite; }}
    .ring:nth-child(2) {{ width: 700px; height: 700px; border-color: rgba(16, 185, 129, 0.4); animation: spin-ring 15s linear infinite reverse; }}
    .ring:nth-child(3) {{ width: 800px; height: 800px; border-color: rgba(239, 68, 68, 0.3); animation: spin-ring 20s linear infinite; }}

    /* 4. Main Text (Glowing like World News) */
    .hero-text {{
        position: relative;
        z-index: 10;
        text-align: center;
        margin-top: 15vh;
        font-family: 'Arial Black', sans-serif;
    }}

    .title-glow {{
        font-size: 90px;
        font-weight: 900;
        color: #ffffff;
        text-transform: uppercase;
        letter-spacing: 5px;
        text-shadow: 
            0 0 10px #fff,
            0 0 20px #38bdf8,
            0 0 40px #38bdf8,
            0 0 80px #38bdf8,
            0 0 120px #38bdf8;
        animation: text-pulse 2s infinite alternate;
        margin-bottom: 0px;
        line-height: 1;
    }}

    .subtitle-glow {{
        font-size: 30px;
        color: #e2e8f0;
        font-weight: bold;
        letter-spacing: 8px;
        text-transform: uppercase;
        text-shadow: 0 0 15px rgba(255, 255, 255, 0.8);
        margin-top: 10px;
    }}

    /* Animations */
    @keyframes spin-earth {{
        0% {{ transform: translate(-50%, -50%) rotate(0deg); }}
        100% {{ transform: translate(-50%, -50%) rotate(360deg); }}
    }}
    
    @keyframes spin-ring {{
        0% {{ transform: translate(-50%, -50%) rotate(75deg) rotateZ(0deg); }}
        100% {{ transform: translate(-50%, -50%) rotate(75deg) rotateZ(360deg); }}
    }}

    @keyframes text-pulse {{
        0% {{ text-shadow: 0 0 10px #fff, 0 0 20px #38bdf8, 0 0 40px #38bdf8; }}
        100% {{ text-shadow: 0 0 20px #fff, 0 0 40px #38bdf8, 0 0 80px #38bdf8, 0 0 120px #38bdf8; }}
    }}

    /* Hide Streamlit Header */
    header {{visibility: hidden;}}
    </style>

    <!-- 3D EARTH & RINGS -->
    <div class="earth-container">
        <img src="{earth_src}" class="earth-img" alt="Earth">
    </div>
    
    <div class="ring"></div>
    <div class="ring"></div>
    <div class="ring"></div>

    <!-- MAIN TEXT -->
    <div class="hero-text">
        <div class="title-glow">Welcome to<br>VeriFlow</div>
        <div class="subtitle-glow">Global Misinformation Defense</div>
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
  st.markdown("---")
  st.subheader("🔑 API Settings")
  gemini_key = st.text_input("Enter Gemini API Key:", type="password")
  if gemini_key:
    st.success("API Key Configured!")
    st.session_state["gemini_key"] = gemini_key
  st.markdown("---")
  st.info("👈 Navigate through the modules above.")
