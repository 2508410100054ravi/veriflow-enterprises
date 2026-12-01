import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

st.title("🚨 Live Threat Alerts & Fake News Tracker")
st.write("Track the most dangerous misinformation campaigns circulating today and over the past 10 days.")

st.markdown("---")

# --- SECTION 1: TOP ACTIVE RUMOURS TODAY ---
st.subheader("🔥 Top Active Rumours Today")
st.write("These are the highest-risk fake news spreading right now on WhatsApp and Social Media.")

c1, c2, c3 = st.columns(3)

with c1:
    st.error("**CRITICAL: Deepfake Audio**\n\nA viral audio clip claiming a politician is resigning. *Fact-check: AI-generated deepfake.*")
    st.warning("**HIGH: Fake RBI Circular**\n\nA fake notice about bank withdrawal limits. *Fact-check: No such order exists.*")

with c2:
    st.error("**CRITICAL: Alien Landing**\n\nA video claiming aliens landed in New Delhi. *Fact-check: Video from a sci-fi movie.*")
    st.warning("**HIGH: Free iPhone Scheme**\n\nLink circulating for free iPhones from the government. *Fact-check: Phishing scam.*")

with c3:
    st.error("**CRITICAL: Election Rigging**\n\nOld video passed off as recent election fraud. *Fact-check: Video is 5 years old.*")
    st.warning("**HIGH: Health Cure**\n\nRumour about a specific home remedy curing all diseases. *Fact-check: Medically false.*")

st.markdown("---")

# --- SECTION 2: 10-DAY HISTORY TABLE ---
st.subheader("📅 Last 10 Days Fake News History")
st.write("A chronological log of major fake news detected by our system over the last 10 days.")

# Generating dynamic data
def generate_history_data():
    data = []
    today = datetime.now()
    
    fake_news_templates = [
        "Fake video of train accident circulated as recent",
        "Rumour of bank collapse sparks panic",
        "Deepfake video of actor endorsing a product",
        "Fake government notification on new tax rules",
        "Old flood images passed off as current disaster",
        "False news about a celebrity's death",
        "Fake job recruitment scam for government posts",
        "AI-generated image of a political protest",
        "Fake health advisory on social media",
        "Rumour of a major stock market crash",
        "Fake finance news regarding loan waivers",
        "Scam message asking for OTP for electricity bill"
    ]
    
    categories = ["Politics", "Health", "Finance", "Entertainment", "Scam", "Crime"]
    sources = ["WhatsApp Forward", "Twitter (X)", "Facebook", "Instagram Reels", "Telegram Group"]

    for i in range(10):
        date_str = (today - timedelta(days=i)).strftime("%d-%b-%Y")
        
        # Generate 2-3 news per day
        for _ in range(2):
            news = random.choice(fake_news_templates)
            cat = random.choice(categories)
            src = random.choice(sources)
            severity = random.choice(["Critical", "High", "Medium"])
            
            data.append({
                "Date": date_str,
                "Fake News / Rumour": news,
                "Category": cat,
                "Source Platform": src,
                "Threat Level": severity
            })
    return pd.DataFrame(data)

df_history = generate_history_data()

st.dataframe(
    df_history, 
    use_container_width=True, 
    hide_index=True
)

st.markdown("---")

# --- SECTION 3: SMART SEARCH FUNCTIONALITY ---
st.subheader("🔍 Search Fake News Database")
st.write("Search across all columns (Title, Category, Source, Threat Level).")

# Input box for search
search_query = st.text_input("Enter keyword (e.g., 'election', 'bank', 'deepfake', 'Finance'):")

if search_query:
    # Convert search to lowercase and check against ALL columns
    query = search_query.lower()
    
    # This smart filter checks if the query exists in ANY of the text columns
    mask = df_history.apply(lambda row: row.astype(str).str.lower().str.contains(query).any(), axis=1)
    filtered_df = df_history[mask]
    
    if not filtered_df.empty:
        st.success(f"Found {len(filtered_df)} results for '{search_query}':")
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    else:
        st.warning(f"No results found for '{search_query}'. This rumour might be new, unverified, or not in our top 10-day database.")

st.markdown("---")
st.caption("Note: This is a live simulated database for demonstration purposes.")
