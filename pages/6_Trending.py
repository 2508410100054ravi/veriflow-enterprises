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
  encoded_query = urllib.parse.quote(query)
  return f"https://www.youtube.com/results?search_query={encoded_query}"


# --- DISPLAY NEWS FUNCTION ---
def display_news_section(title, category_name):
  st.markdown(f"### {title}")

  with st.spinner(f"Fetching live {title} news..."):
    # Ab hum exact category ka naam pass kar rahe hain
    news = get_category_news(category_name)

    # Fallback agar API block ho jaye
    if not news:
      st.info("Live server is busy. Showing cached news for demonstration.")
      news = [
          {
              "title": f"Latest updates on {category_name} you need to know",
              "link": "#",
              "source": "System",
          }
          for _ in range(5)
      ]

    # Ab hum 10 news tak loop chalayenge
    for n in news:
      yt_link = get_youtube_link(n["title"])

      with st.container():
        st.markdown(f"**📰 {n['title']}**")
        st.caption(f"Source: {n['source']}")

        col1, col2 = st.columns([1, 4])
        with col1:
          st.markdown(f"[📖 Read Article]({n['link']})")
        with col2:
          st.markdown(f"[▶️ Watch Video on YouTube]({yt_link})")
        st.markdown(
            "<hr style='margin: 10px 0px; border: 0.5px solid #333;'>",
            unsafe_allow_html=True,
        )


# --- MAIN UI WITH TABS ---
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🇮🇳 India",
    "🌍 World",
    "📚 Education",
    "💻 Tech & Business",
    "🎬 Cinema",
    "🏏 Sports",
])

with tab1:
  display_news_section("Top Trending in India", "India")

with tab2:
  display_news_section("Top International News", "World")

with tab3:
  display_news_section("Education Updates", "Education")

with tab4:
  display_news_section("Technology & Business", "Technology")

with tab5:
  display_news_section("Bollywood & Entertainment", "Entertainment")

with tab6:
  display_news_section("Sports Highlights", "Sports")

st.success(
    "💡 Click 'Read Article' for details, or 'Watch Video' for visual coverage."
)
