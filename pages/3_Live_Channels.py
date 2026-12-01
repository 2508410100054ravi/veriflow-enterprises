import streamlit as st
from utils.scraper import fetch_news

st.title("📡 Top Indian News Channels")
st.write("Top 3 live news from major Indian news networks.")

channels = [
    "NDTV",
    "Times of India",
    "Aaj Tak",
    "Hindustan Times",
    "India Today",
    "Republic World",
]

for ch in channels:
    st.subheader(f"📺 {ch}")
    # Fetch news specifically from this channel's website
    news = fetch_news(f"site:{ch.lower().replace(' ', '')}.com", 3)

    if news:
        for n in news:
            st.markdown(f'**[{n["title"]}]({n["link"]})** - *{n["date"]}*')
    else:
        st.info(f"Could not fetch live news for {ch} right now.")
    st.markdown("---")
