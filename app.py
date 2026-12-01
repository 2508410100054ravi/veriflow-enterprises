import base64
import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)


# Image ko load karne ka function
def get_base64_of_bin_file(bin_file):
  try:
    with open(bin_file, "rb") as f:
      data = f.read()
    return base64.b64encode(data).decode()
  except Exception:
    return ""


# Earth image load karo (agar nahi mile toh default image)
earth_b64 = get_base64_of_bin_file("earth.png")
if earth_b64:
  earth_src = f"data:image/png;base64,{earth_b64}"
else:
  earth_src = "https://upload.wikimedia.org/wikipedia/commons/thumb/2/22/Earth_Western_Hemisphere_transparent_background.png/600px-Earth_Western_Hemisphere_transparent_background.png"

st.markdown(
    f"""
    <style>
    /* 1. Space Background */
    .stApp {{
        background: radial-gradient(circle at center, #050a15 0%, #000000 100%);
        overflow: hidden;
    }}

    /* 2. The 3D Earth Container (Rotation) */
    .earth-container {{
        position: absolute;
        top: 45%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 550px;
        height: 550px;
        z-index: 1;
        /* 3D Rotate Animation */
        animation: spin-earth 25s linear infinite;
        perspective: 1200px;
    }}

    .earth-img {{
        width: 100%;
        height: 100%;
        border-radius: 50%;
        box-shadow: 0 0 80px rgba(0, 150, 255, 0.7), inset -40px -40px 80px rgba(0,0,0,1);
        filter: contrast(1.2) brightness(1.2);
    }}

    /* 3. Glowing Rings (Orbit) */
    .ring {{
        position: absolute;
        top: 45%;
        left: 50%;
        border-radius: 50%;
        border: 2px solid rgba(56, 189, 248, 0.4);
        box-shadow: 0 0 40px rgba(56, 189, 248, 0.4);
        z-index: 2;
        transform: translate(-50%, -50%) rotate(70deg);
    }}
    .ring:nth-child(1) {{ width: 700px; height: 700px; animation: spin-ring 12s linear infinite; border-top: 3px solid #fff; }}
    .ring:nth-child(2) {{ width: 850px; height: 850px; border-color: rgba(0, 255, 255, 0.2); animation: spin-ring 20s linear infinite reverse; }}

    /* 4. 3D Text (WORLD NEWS Style) */
    .hero-text {{
        position: relative;
        z-index: 10;
        text-align: center;
        margin-top: 18vh;
        font-family: 'Impact', 'Arial Black', sans-serif;
    }}

    .title-glow {{
        font-size: 120px;
        font-weight: 900;
        color: #ffffff;
        text-transform: uppercase;
        letter-spacing: 5px;
        /* 3D Block Shadow */
        text-shadow: 
            2px 2px 0px #777,
            4px 4px 0px #555,
            6px 6px 0px #333,
            8px 8px 10px rgba(0,0,0,0.8),
            0 0 30px #fff,
            0 0 60px #38bdf8,
            0 0 100px #38bdf8;
        margin-bottom: -10px;
        line-height: 0.9;
    }}

    .subtitle-glow {{
        font-size: 32px;
        color: #ffffff;
        font-weight: 700;
        letter-spacing: 10px;
        text-transform: uppercase;
        text-shadow: 0 0 15px #38bdf8, 0 0 30px #38bdf8;
        margin-top: 30px;
        background: rgba(0,0,0,0.5);
        padding: 10px 20px;
        border-radius: 10px;
        display: inline-block;
    }}

    /* Animations */
    @keyframes spin-earth {{
        0% {{ transform: translate(-50%, -50%) rotateY(0deg); }}
        100% {{ transform: translate(-50%, -50%) rotateY(360deg); }}
    }}
    
    @keyframes spin-ring {{
        0% {{ transform: translate(-50%, -50%) rotate(70deg) rotateZ(0deg); }}
        100% {{ transform: translate(-50%, -50%) rotate(70deg) rotateZ(360deg); }}
    }}

    header {{visibility: hidden;}}
    </style>

    <!-- 3D EARTH & RINGS -->
    <div class="earth-container">
        <img src="{earth_src}" class="earth-img" alt="Earth">
    </div>
    
    <div class="ring"></div>
    <div class="ring"></div>

    <!-- MAIN TEXT -->
    <div class="hero-text">
        <div class="title-glow">WORLD<br>NEWS</div>
        <div class="subtitle-glow">WELCOME TO VERIFLOW</div>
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
