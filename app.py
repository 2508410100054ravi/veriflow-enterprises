import streamlit as st

st.set_page_config(
    page_title="VeriFlow Enterprise", page_icon="🏢", layout="wide"
)

st.markdown("""
    <style>
    .stApp { background-color: #0b0f19; color: #e2e8f0; }
    h1, h2, h3 { color: #38bdf8; }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🏢 VeriFlow Inc.")
    st.markdown("---")
    # Yahan API Key save hogi
    st.subheader("🔑 API Settings")
    gemini_key = st.text_input("Enter Gemini API Key:", type="password")
    if gemini_key:
        st.success("API Key Configured!")
        st.session_state["gemini_key"] = gemini_key

    st.markdown("---")
    st.info("Navigate using the pages above!")

st.title("Welcome to VeriFlow Enterprise")
st.write("Please select a page from the sidebar to begin.")
