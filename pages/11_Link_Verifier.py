import urllib.parse
import streamlit as st
from utils.ai_engine import verify_news_with_ai
from utils.scraper import fetch_news

st.title("🔗 Fake Link / URL Verifier")
st.write(
    "Paste any suspicious link (WhatsApp forward, news article URL) to verify"
    " if the domain and content are trustworthy."
)

url_input = st.text_input(
    "Enter URL (e.g., https://fake-news-site.com/article):"
)

if st.button("🕵️ Analyze Link", use_container_width=True):
  if not url_input.strip():
    st.warning("Please enter a URL first.")
  else:
    with st.spinner("Extracting domain and searching for reports..."):
      # Extract domain name from URL
      try:
        domain = urllib.parse.urlparse(url_input).netloc
        if not domain:
          domain = url_input.split("/")[0]
      except Exception:
        domain = url_input

      st.info(f"Analyzing Domain: **{domain}**")

      # AI-based domain check prompt
      api_key = st.session_state.get("gemini_key", "")
      if not api_key:
        st.error("⚠️ Please enter your Gemini API Key in the left sidebar first!")
      else:
        # Hum AI ko bolege ki yeh domain check kare
        prompt = (
            f"Is the domain '{domain}' known for spreading fake news, scams, or"
            " phishing? Answer strictly in format: 'VERDICT:"
            " SUSPICIOUS/SAFE. Reason: [Explain briefly]'."
        )

        # Sending prompt to AI (using existing engine)
        ai_response = verify_news_with_ai(
            prompt, ["Security database check"], api_key
        )

        st.markdown("### 🤖 Security Analysis:")
        if "SUSPICIOUS" in ai_response.upper() or "FAKE" in ai_response.upper():
          st.error(ai_response)
          st.markdown(
              "🚨 **Warning:** Do not enter personal details on this website."
          )
        else:
          st.success(ai_response)
          st.markdown(
              "✅ **Safe:** This domain appears to be safe based on AI knowledge."
          )

        st.markdown("---")
        st.markdown("### 📰 Recent Web Context:")
        st.write("Searching recent internet mentions for this domain...")
        news = fetch_news(domain, 3)
        if news:
          for n in news:
            st.markdown(f"- [{n['title']}]({n['link']})")
        else:
          st.info("No recent news articles found mentioning this domain.")
