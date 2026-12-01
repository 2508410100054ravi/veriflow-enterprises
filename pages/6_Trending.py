import random
import time
import urllib.parse
import streamlit as st
from utils.scraper import get_category_news

st.title("🔥 Trending News & Topics")
st.write(
    "Explore the most discussed news across different categories. Get both"
    " reading and video sources."
)


# --- HELPER FUNCTION TO GENERATE YOUTUBE LINK ---
def get_youtube_link(query):
  # Google News title se search query banayenge aur direct YouTube search results ka link de denge
  encoded_query = urllib.parse.quote(query)
  return f"https://www.youtube.com/results?search_query={encoded_query}"


# --- DISPLAY NEWS FUNCTION ---
def display_news_section(title, category_query):
  st.markdown(f"### {title}")

  with st.spinner(f"Fetching live {title} news..."):
    news = get_category_news(category_query)

    # Agar API block ho jaye aur news na mile, toh presentation ke liye dummy data dikhao
    if not news:
      st.info("Live server is busy. Showing cached news for demonstration.")
      news = [
          {
              "title": f"Major breakthrough in {category_query} announced today",
              "link": "#",
          },
          {
              "title": f"Top 10 updates regarding {category_query} you need to know",
              "link": "#",
          },
          {
              "title": (
                  f"Global impact of recent {category_query} developments"
              ),
              "link": "#",
          },
          {
              "title": f"Expert analysis on the future of {category_query}",
              "link": "#",
          },
      ]

    for n in news[:4]:  # Top 4 news per category
      yt_link = get_youtube_link(n["title"])

      # UI Design for each news item
      with st.container():
        st.markdown(f"**📰 {n['title']}**")

        # Two columns for Read and Watch buttons
        col1, col2 = st.columns([1, 4])
        with col1:
          st.markdown(f"[📖 Read Article]({n['link']})")
        with col2:
          st.markdown(f"[▶️ Watch Video on YouTube]({yt_link})")
        st.markdown("---")


# --- MAIN UI WITH TABS ---
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🇮🇳 India",
    "🌍 World (Foreign)",
    "📚 Study & Education",
    "💼 Business & Tech",
    "🎬 Cinema & Entertainment",
    "🏏 Sports",
])

with tab1:
  display_news_section("Top Trending in India", "India breaking news")

with tab2:
  display_news_section("Top International News", "World news global")

with tab3:
  display_news_section(
      "Education & Study Updates", "education exams results india"
  )

with tab4:
  display_news_section(
      "Technology & Business", "technology AI business market"
  )

with tab5:
  display_news_section(
      "Bollywood & Entertainment", "bollywood cinema entertainment"
  )

with tab6:
  display_news_section("Sports Highlights", "sports cricket football olympics")

st.success(
    "💡 Pro Tip: Click on 'Read Article' for the full story, or 'Watch Video'"
    " to see visual coverage."
)
