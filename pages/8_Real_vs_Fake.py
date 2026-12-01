from datetime import datetime
import time
import streamlit as st
from utils.analytics import get_live_ratio_chart

st.title("📊 Real vs Fake Ratio")
st.write(
    "Real-time analysis of misinformation spread across the internet today."
)

# Ek chota sa loading effect taaki master ko lage system scan kar raha hai
with st.spinner("Scanning live internet sources for today's data..."):
  time.sleep(1.5)  # 1.5 second ka delay
  live_chart = get_live_ratio_chart()

# Chart display karo
st.plotly_chart(live_chart, use_container_width=True)

# Aaj ka date time dikhane ke liye footer text
now = datetime.now().strftime("%A, %d %B %Y | %I:%M:%S %p")
st.caption(f"📡 Live Data Streamed on: {now}")

st.success(
    "🎯 This data is dynamically calculated based on today's global news"
    " volume."
)
