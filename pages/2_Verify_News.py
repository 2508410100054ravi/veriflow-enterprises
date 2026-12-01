import streamlit as st
from utils.ai_engine import verify_news_with_ai
from utils.scraper import fetch_news

st.title("🔍 AI Verification Engine")
st.write(
    "Paste any news claim below. Our system will fetch live news and use Gemini"
    " AI to verify it."
)

user_claim = st.text_area("Paste News Claim Here:", height=120)

if st.button("🚀 Verify Now", use_container_width=True):
    if not user_claim.strip():
        st.warning("Please enter a claim to verify.")
    else:
        with st.spinner("Fetching live news and calling Gemini AI..."):
            # 1. Fetch live news from Google RSS
            live_news = fetch_news(user_claim, 5)
            titles = [n["title"] for n in live_news]

            # 2. Get API key from session
            api_key = st.session_state.get("gemini_key", "")

            if not api_key:
                st.error(
                    "⚠️ Please enter your Gemini API Key in the left sidebar"
                    " first!"
                )
            else:
                # 3. Ask Gemini AI
                ai_response = verify_news_with_ai(user_claim, titles, api_key)

                st.markdown("### 🤖 AI Verdict:")
                if "VERDICT: REAL" in ai_response:
                    st.success(ai_response)
                else:
                    st.error(ai_response)

                st.markdown("### 📰 Live Sources Checked:")
                if live_news:
                    for n in live_news:
                        st.markdown(f"- [{n['title']}]({n['link']})")
                else:
                    st.info("No live news found for this query.")
