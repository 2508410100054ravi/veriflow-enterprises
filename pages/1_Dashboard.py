import streamlit as st
from utils.analytics import get_ratio_chart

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
    st.plotly_chart(get_ratio_chart(), use_container_width=True)

with col2:
    st.subheader("Server Load Analysis")
    import pandas as pd
    import plotly.express as px

    df = pd.DataFrame({
        "Time": ["10 AM", "12 PM", "2 PM", "4 PM", "6 PM"],
        "Requests": [1200, 2500, 1800, 3000, 2800],
    })
    fig = px.line(
        df,
        x="Time",
        y="Requests",
        template="plotly_dark",
        color_discrete_sequence=["#38bdf8"],
    )
    st.plotly_chart(fig, use_container_width=True)
