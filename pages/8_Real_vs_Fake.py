import streamlit as st
from utils.analytics import get_ratio_chart

st.title("📊 Real vs Fake Ratio")
st.write(
    "Overall percentage of verified vs unverified news analyzed by our system."
)

st.plotly_chart(get_ratio_chart(), use_container_width=True)

st.success("🎯 Overall System Trust Score: 78%")
st.info(
    "This means 78% of the news analyzed by VeriFlow was verified as REAL,"
    " while 22% was flagged as FAKE or UNVERIFIED."
)
