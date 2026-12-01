import time
import streamlit as st
from utils.scraper import fetch_news

st.title("📡 Global News Hub")
st.write(
    "Top 5 live news from 20+ major Indian and International networks."
    " (Updated Real-time)"
)

# List of 20+ Top News Channels (India + Foreign)
indian_channels = [
    "NDTV",
    "Times of India",
    "Aaj Tak",
    "Hindustan Times",
    "India Today",
    "Republic World",
    "The Hindu",
    "Indian Express",
    "News18 India",
    "Zee News",
]

foreign_channels = [
    "BBC News",
    "CNN",
    "The New York Times",
    "The Guardian",
    "Reuters",
    "Al Jazeera",
    "Fox News",
    "The Washington Post",
    "Bloomberg",
    "CNBC",
]

# Create Tabs for India and Foreign
tab1, tab2 = st.tabs(["🇮🇳 Indian News Channels", "🌍 Foreign News Channels"])


def display_news(channel_list):
  for ch in channel_list:
    st.subheader(f"📺 {ch}")

    # Spinner dikhane ke liye ek chota placeholder
    with st.spinner(f"Fetching live news from {ch}..."):
      # Fetching top 5 news live from Google News
      news = fetch_news(f"site:{ch.lower().replace(' ', '')}.com", 5)

      # Agar upar wale domain se na mile, toh channel ke naam se search karo
      if not news:
        news = fetch_news(f"{ch} news", 5)

      if news:
        for n in news:
          # News ka link aur title dikhana
          st.markdown(f"**[{n['title']}]({n['link']})**")
          st.caption(f"🕒 Date: {n['date']} | 📰 Source: {n['source']}")
      else:
        st.info(
            f"Could not fetch live news for {ch} right now. Server might be"
            " busy."
        )

    st.markdown("---")


with tab1:
  st.markdown("### Major Indian Networks")
  display_news(indian_channels)

with tab2:
  st.markdown("### Major International Networks")
  display_news(foreign_channels)
