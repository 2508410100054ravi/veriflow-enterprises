import streamlit as st

st.title("⚙️ System Settings")
st.write("Configure system parameters and AI settings here.")

st.info("🔑 Your Gemini API Key is managed in the main sidebar on the left.")

st.subheader("AI Matching Threshold")
st.slider(
    "Minimum Similarity Score (0.0 to 1.0)",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05,
)

st.subheader("Danger Zone")
st.button("Clear Cache & Restart App", type="primary")
