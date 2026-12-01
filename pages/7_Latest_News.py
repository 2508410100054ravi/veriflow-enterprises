import streamlit as st
from utils.scraper import fetch_news

st.title("📰 Latest Verified News")
st.write("The latest news articles fetched live from Google News.")

news = fetch_news("India breaking news", 10)

if news:
    for n in news:
        st.markdown(f'**[{n["title"]}]({n["link"]})**')
        st.caption(f"Source: {n['source']} | Time: {n['date']}")
        st.markdown("---")
else:
    st.warning("Could not fetch live news at the moment.")
