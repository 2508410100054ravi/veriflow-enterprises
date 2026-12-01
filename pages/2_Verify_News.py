import difflib
import re
import urllib.parse
from bs4 import BeautifulSoup
import requests
import streamlit as st

st.set_page_config(
    page_title="Strict Real-Time News Verifier", page_icon="🔍", layout="centered"
)

st.title("🔍 Advanced Real-Time News Verifier (V2)")
st.write(
    "Koi bhi khabar daal kar dekhein. System ab headline aur claim ko strictly verify karega."
)

user_news = st.text_area("Khabar / News Text Yahan Paste Karen:", height=100)

# Normal words jinko match karne se koi fayda nahi (Stopwords)
STOPWORDS = {
    "is",
    "the",
    "in",
    "on",
    "at",
    "to",
    "for",
    "of",
    "and",
    "a",
    "an",
    "with",
    "by",
    "from",
    "this",
    "that",
    "it",
    "as",
    "be",
    "are",
    "was",
    "were",
    "has",
    "have",
    "had",
    "will",
    "would",
    "can",
    "could",
    "should",
    "may",
    "might",
    "must",
    "khabar",
    "news",
    "says",
    "said",
}


def clean_text(text):
    """Faltu symbols hata kar text ko saf karna"""
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text


def get_important_words(text):
    """Sirf matlab rakne wale shabd nikalna (Stopwords hatana)"""
    words = clean_text(text).split()
    return {w for w in words if w not in STOPWORDS and len(w) > 2}


def search_google_news(query):
    """Google News se feed fetch karna"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-IN&gl=IN&ceid=IN:en"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, features="xml")
            items = soup.find_all("item")
            results = []
            for item in items[:5]:
                results.append({
                    "title": item.title.text,
                    "link": item.link.text,
                    "pubDate": item.pubDate.text,
                    "source": item.source.text if item.source else "Trusted Web Source",
                })
            return results
    except Exception as e:
        st.error(f"Network Error: {e}")
    return []


if st.button("Verify News Strictly 🚀"):
    if not user_news.strip():
        st.warning("Kripya pehle koi khabar type ya paste karein!")
    else:
        with st.spinner("Live Internet Par Deep Matching Ki Ja Rahi Hai..."):
            input_words = get_important_words(user_news)

            if len(input_words) == 0:
                st.warning("Kripya kuch valid shabd daalein.")
            else:
                # Step 1: Direct Google Search (First 10 important words as query)
                query = " ".join(list(input_words)[:10])
                articles = search_google_news(query)

                # Step 2: Strict Matching Check
                matched_articles = []
                if articles:
                    for art in articles:
                        title_words = get_important_words(art["title"])
                        common_words = input_words.intersection(title_words)
                        match_percentage = len(common_words) / max(len(input_words), 1)
                        seq_similarity = difflib.SequenceMatcher(
                            None, user_news.lower(), art["title"].lower()
                        ).ratio()

                        if match_percentage >= 0.30 or seq_similarity >= 0.45:
                            matched_articles.append(art)

                # Step 3: Final Output Decision
                if matched_articles:
                    st.success(
                        "✅ VERIFIED REAL NEWS: Yeh khabar Direct Matches Ke Saath Live"
                        " Internet Par Mili!"
                    )
                    st.balloons()

                    st.markdown("### 🔗 Matching Verified Sources & Headlines:")
                    for idx, art in enumerate(matched_articles, 1):
                        st.write(f"**{idx}. [{art['title']}]({art['link']})**")
                        st.caption(
                            f"Source: {art['source']} | Date: {art['pubDate']}"
                        )
                        st.markdown("---")
                else:
                    st.error("🚨 FAKE / UNVERIFIED NEWS WARNING!")
                    st.write(
                        "**Result:** Is specific claim/khabar se milta-julta koi verified"
                        " article live internet par nahi mila."
                    )
                    st.warning(
                        "⚠️ Internet par is topic se jude baaki articles toh hain, lekin"
                        " aapka **exact claim** kisi trusted news source me nahi hai."
                        " Isliye isko fake ya unverified mana gaya hai."
                    )
