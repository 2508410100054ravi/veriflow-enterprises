from datetime import datetime
import urllib.parse
import streamlit as st

st.title("📰 Today's Newspaper Library")
st.write(
    "Read today's full e-Paper (PDF) from top Indian and Foreign newspapers."
)

# --- DYNAMIC DATE GENERATION ---
# Aaj ki date nikal rahe hain taaki link dynamic rahe
today = datetime.now()
date_str = today.strftime("%d %B %Y")  # Example: 02 December 2026
date_short = today.strftime("%d-%m-%Y")  # Example: 02-12-2026

st.info(f"🗓️ Showing newspapers for: **{date_str}**")


# --- HELPER FUNCTION FOR UI CARDS ---
def render_paper_card(paper_name, logo_emoji, pdf_url, website_url):
  with st.container():
    col1, col2 = st.columns([1, 4])
    with col1:
      st.markdown(
          f"<h1 style='text-align: center; margin: 0;'>{logo_emoji}</h1>",
          unsafe_allow_html=True,
      )
    with col2:
      st.markdown(f"**{paper_name}**")
      st.markdown(
          f"[📄 Read Today's ePaper PDF]({pdf_url}) &nbsp;|&nbsp; [🌐 Visit"
          f" Website]({website_url})"
      )
    st.markdown(
        "<hr style='margin: 5px 0px; border: 0.5px solid #333;'>",
        unsafe_allow_html=True,
    )


# --- TABS FOR INDIAN AND FOREIGN ---
tab1, tab2 = st.tabs(
    ["🇮🇳 Top 20 Indian Newspapers", "🌍 Top 20 Foreign Newspapers"]
)

# ==========================================
# TAB 1: INDIAN NEWSPAPERS
# ==========================================
with tab1:
  st.subheader("Major Indian Publications")

  # Hindi & English Newspapers with their ePaper link patterns
  # Note: Kuch websites direct PDF nahi deti, unka ePaper portal link diya gaya hai.
  indian_papers = [
      {
          "name": "The Times of India",
          "emoji": "📰",
          "epaper": "https://epaper.timesgroup.com/",
          "web": "https://timesofindia.indiatimes.com/",
      },
      {
          "name": "The Hindu",
          "emoji": "📰",
          "epaper": "https://epaper.thehindu.com/",
          "web": "https://www.thehindu.com/",
      },
      {
          "name": "Hindustan Times",
          "emoji": "📰",
          "epaper": "https://epaper.hindustantimes.com/",
          "web": "https://www.hindustantimes.com/",
      },
      {
          "name": "Dainik Jagran",
          "emoji": "📰",
          "epaper": "https://epaper.jagran.com/",
          "web": "https://www.jagran.com/",
      },
      {
          "name": "Amar Ujala",
          "emoji": "📰",
          "epaper": "https://epaper.amarujala.com/",
          "web": "https://www.amarujala.com/",
      },
      {
          "name": "Dainik Bhaskar",
          "emoji": "📰",
          "epaper": "https://epaper.bhaskar.com/",
          "web": "https://www.bhaskar.com/",
      },
      {
          "name": "The Indian Express",
          "emoji": "📰",
          "epaper": "https://epaper.indianexpress.com/",
          "web": "https://indianexpress.com/",
      },
      {
          "name": "Navbharat Times",
          "emoji": "📰",
          "epaper": "https://epaper.navbharattimes.indiatimes.com/",
          "web": "https://navbharattimes.indiatimes.com/",
      },
      {
          "name": "The Economic Times",
          "emoji": "💼",
          "epaper": "https://epaper.indiatimes.com/",
          "web": "https://economictimes.indiatimes.com/",
      },
      {
          "name": "Deccan Herald",
          "emoji": "📰",
          "epaper": "https://www.deccanherald.com/epaper",
          "web": "https://www.deccanherald.com/",
      },
      {
          "name": "The Telegraph",
          "emoji": "📰",
          "epaper": "https://www.telegraphindia.com/epaper",
          "web": "https://www.telegraphindia.com/",
      },
      {
          "name": "The Tribune",
          "emoji": "📰",
          "epaper": "https://www.tribuneindia.com/epaper",
          "web": "https://www.tribuneindia.com/",
      },
      {
          "name": "Mint",
          "emoji": "💼",
          "epaper": "https://epaper.livemint.com/",
          "web": "https://www.livemint.com/",
      },
      {
          "name": "The Statesman",
          "emoji": "📰",
          "epaper": "https://www.thestatesman.com/epaper",
          "web": "https://www.thestatesman.com/",
      },
      {
          "name": "Business Standard",
          "emoji": "💼",
          "epaper": "https://epaper.business-standard.com/",
          "web": "https://www.business-standard.com/",
      },
      {
          "name": "Punjab Kesari",
          "emoji": "📰",
          "epaper": "https://epaper.punjabkesari.in/",
          "web": "https://www.punjabkesari.in/",
      },
      {
          "name": "Sandesh",
          "emoji": "📰",
          "epaper": "https://epaper.sandesh.com/",
          "web": "https://www.sandesh.com/",
      },
      {
          "name": "Lokmat",
          "emoji": "📰",
          "epaper": "https://epaper.lokmat.com/",
          "web": "https://www.lokmat.com/",
      },
      {
          "name": "Mathrubhumi",
          "emoji": "📰",
          "epaper": "https://epaper.mathrubhumi.com/",
          "web": "https://www.mathrubhumi.com/",
      },
      {
          "name": "Anandabazar Patrika",
          "emoji": "📰",
          "epaper": "https://epaper.anandabazar.com/",
          "web": "https://www.anandabazar.com/",
      },
  ]

  for p in indian_papers:
    render_paper_card(p["name"], p["emoji"], p["epaper"], p["web"])

# ==========================================
# TAB 2: FOREIGN NEWSPAPERS
# ==========================================
with tab2:
  st.subheader("Global Publications")

  foreign_papers = [
      {
          "name": "The New York Times (US)",
          "emoji": "🌍",
          "epaper": "https://www.nytimes.com/",
          "web": "https://www.nytimes.com/",
      },
      {
          "name": "The Washington Post (US)",
          "emoji": "🌍",
          "epaper": "https://www.washingtonpost.com/",
          "web": "https://www.washingtonpost.com/",
      },
      {
          "name": "The Wall Street Journal (US)",
          "emoji": "💼",
          "epaper": "https://www.wsj.com/",
          "web": "https://www.wsj.com/",
      },
      {
          "name": "The Guardian (UK)",
          "emoji": "🌍",
          "epaper": "https://www.theguardian.com/",
          "web": "https://www.theguardian.com/",
      },
      {
          "name": "The Times (UK)",
          "emoji": "🌍",
          "epaper": "https://www.thetimes.co.uk/",
          "web": "https://www.thetimes.co.uk/",
      },
      {
          "name": "Financial Times (UK)",
          "emoji": "💼",
          "epaper": "https://www.ft.com/",
          "web": "https://www.ft.com/",
      },
      {
          "name": "BBC News (UK)",
          "emoji": "📻",
          "epaper": "https://www.bbc.com/news",
          "web": "https://www.bbc.com/news",
      },
      {
          "name": "The Sydney Morning Herald (AUS)",
          "emoji": "🌍",
          "epaper": "https://www.smh.com.au/",
          "web": "https://www.smh.com.au/",
      },
      {
          "name": "Le Monde (France)",
          "emoji": "🌍",
          "epaper": "https://www.lemonde.fr/",
          "web": "https://www.lemonde.fr/",
      },
      {
          "name": "Der Spiegel (Germany)",
          "emoji": "🌍",
          "epaper": "https://www.spiegel.de/",
          "web": "https://www.spiegel.de/",
      },
      {
          "name": "Al Jazeera (Qatar)",
          "emoji": "🌍",
          "epaper": "https://www.aljazeera.com/",
          "web": "https://www.aljazeera.com/",
      },
      {
          "name": "The Straits Times (Singapore)",
          "emoji": "🌍",
          "epaper": "https://www.straitstimes.com/",
          "web": "https://www.straitstimes.com/",
      },
      {
          "name": "South China Morning Post (HK)",
          "emoji": "🌍",
          "epaper": "https://www.scmp.com/",
          "web": "https://www.scmp.com/",
      },
      {
          "name": "The Japan Times (Japan)",
          "emoji": "🌍",
          "epaper": "https://www.japantimes.co.jp/",
          "web": "https://www.japantimes.co.jp/",
      },
      {
          "name": "The Moscow Times (Russia)",
          "emoji": "🌍",
          "epaper": "https://www.themoscowtimes.com/",
          "web": "https://www.themoscowtimes.com/",
      },
      {
          "name": "CNN (US)",
          "emoji": "📺",
          "epaper": "https://edition.cnn.com/",
          "web": "https://edition.cnn.com/",
      },
      {
          "name": "Reuters (Global)",
          "emoji": "📡",
          "epaper": "https://www.reuters.com/",
          "web": "https://www.reuters.com/",
      },
      {
          "name": "Bloomberg (Global)",
          "emoji": "💼",
          "epaper": "https://www.bloomberg.com/",
          "web": "https://www.bloomberg.com/",
      },
      {
          "name": "The Economist (UK)",
          "emoji": "📊",
          "epaper": "https://www.economist.com/",
          "web": "https://www.economist.com/",
      },
      {
          "name": "Forbes (US)",
          "emoji": "💼",
          "epaper": "https://www.forbes.com/",
          "web": "https://www.forbes.com/",
      },
  ]

  for p in foreign_papers:
    render_paper_card(p["name"], p["emoji"], p["epaper"], p["web"])
