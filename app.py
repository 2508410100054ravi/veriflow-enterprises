import base64
import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprises",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)


# Function to load local image
def get_base64_of_bin_file(bin_file):
  try:
    with open(bin_file, "rb") as f:
      data = f.read()
    return base64.b64encode(data).decode()
  except Exception:
    return ""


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
    }}

    /* 2. FORCE SIDEBAR TO BE WHITE AND VISIBLE */
    [data-testid="stSidebar"] {{
        background-color: #ffffff !important; /* White Background */
        border-right: 2px solid #e2e8f0;
        transform: translateX(0%) !important;
        min-width: 280px !important;
    }}
    
    /* Sidebar ke saare text ko Black/Dark color do */
    [data-testid="stSidebar"] * {{
        color: #0f172a !important;
    }}

    /* Sidebar ke andar ke links (pages) ko style karo */
    [data-testid="stSidebarNav"] a {{
        padding: 10px;
        border-radius: 5px;
        font-weight: 600;
    }}
    [data-testid="stSidebarNav"] a:hover {{
        background-color: #f1f5f9;
        color: #38bdf8 !important;
    }}

    /* Hide the collapse button */
    [data-testid="collapsedControl"] {{
        display: none;
    }}

    /* 3. The Earth Container (Coin Style 3D Rotation) */
    .earth-container {{
        position: fixed; 
        top: 45%;
        left: 60%; /* Right shift kiya taaki sidebar ki jagah bache */
        transform: translate(-50%, -50%);
        width: 500px;
        height: 500px;
        z-index: 1;
        animation: spin-coin 25s linear infinite; 
        perspective: 1000px;
    }}

    .earth-img {{
        width: 100%;
        height: 100%;
        border-radius: 50%;
        box-shadow: 0 0 80px rgba(0, 150, 255, 0.7);
        filter: contrast(1.2) brightness(1.1);
        mix-blend-mode: screen; 
    }}

    /* 4. Glowing Rings */
    .ring {{
        position: fixed;
        top: 45%;
        left: 60%;
        border-radius: 50%;
        border: 2px solid rgba(56, 189, 248, 0.4);
        box-shadow: 0 0 40px rgba(56, 189, 248, 0.4);
        z-index: 2;
        transform: translate(-50%, -50%) rotate(70deg);
    }}
    .ring:nth-child(1) {{ width: 650px; height: 650px; animation: spin-ring 12s linear infinite; border-top: 3px solid #fff; }}
    .ring:nth-child(2) {{ width: 800px; height: 800px; border-color: rgba(0, 255, 255, 0.2); animation: spin-ring 20s linear infinite reverse; }}

    /* 5. 3D Text */
    .hero-text {{
        position: relative;
        z-index: 10;
        text-align: center;
        margin-top: 18vh;
        margin-left: 15%; /* Right shift kiya */
        font-family: 'Impact', 'Arial Black', sans-serif;
    }}

    .title-glow {{
        font-size: 120px;
        font-weight: 900;
        color: #ffffff;
        text-transform: uppercase;
        letter-spacing: 5px;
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

    @keyframes spin-coin {{
        0% {{ transform: translate(-50%, -50%) rotateY(0deg); }}
        100% {{ transform: translate(-50%, -50%) rotateY(360deg); }}
    }}
    
    @keyframes spin-ring {{
        0% {{ transform: translate(-50%, -50%) rotate(70deg) rotateZ(0deg); }}
        100% {{ transform: translate(-50%, -50%) rotate(70deg) rotateZ(360deg); }}
    }}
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
      "<h1 style='text-align: center; color: #38bdf8;'>🌐 VeriFlow</h1>",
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
