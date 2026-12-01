import streamlit as st
from utils.scraper import get_category_news

st.title("🔥 Trending Topics")
st.write("Most discussed topics and news right now.")

# Fetching trending news as a proxy for trending topics
news = get_category_news("Sports")
st.subheader("Trending in Sports")
if news:
    for n in news[:5]:
        st.markdown(f"🔥 **[{n['title']}]({n['link']})**")

st.subheader("Trending on Social Media (Simulated)")
st.write("- #Election2024")
st.write("- #IPLFinal")
st.write("- #NewMovieRelease")
