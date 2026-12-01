import pandas as pd
import plotly.express as px
import streamlit as st
from utils.analytics import get_live_category_chart, get_live_ratio_chart

st.title("🏠 Executive Dashboard")
st.write("Real-time monitoring of system metrics and misinformation trends.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Scans", "45,230", "+12%")
c2.metric("Fake Blocked", "12,450", "+5%")
c3.metric("Live Channels", "50", "Active")
c4.metric("System Health", "98%", "Optimal")

st.markdown("---")
col1, col2 = st.columns(2)

with col1:
  st.subheader("Overall Real vs Fake Ratio")
  # Yahan humne naya function use kiya hai
  st.plotly_chart(get_live_ratio_chart(), use_container_width=True)

with col2:
  st.subheader("Live News Volume by Category")
  # Yahan bhi naya function use kiya hai
  st.plotly_chart(get_live_category_chart(), use_container_width=True)
