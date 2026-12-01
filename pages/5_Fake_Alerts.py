from datetime import datetime, timedelta
import random
import pandas as pd
import streamlit as st

st.title("🚨 Live Threat Alerts & Fake News Tracker")
st.write(
    "Track the most dangerous misinformation campaigns circulating today and"
    " over the past 10 days."
)

st.markdown("---")

# --- SECTION 1: TOP ACTIVE RUMOURS TODAY ---
st.subheader("🔥 Top Active Rumours Today")
st.write(
    "These are the highest-risk fake news spreading right now on WhatsApp and"
    " Social Media."
)

# Creating columns for a dashboard look
c1, c2, c3 = st.columns(3)

with c1:
  st.error(
      "**CRITICAL: Deepfake Audio**\n\nA viral audio clip claiming a politician"
      " is resigning. *Fact-check: AI-generated deepfake.*"
  )
  st.warning(
      "**HIGH: Fake RBI Circular**\n\nA fake notice about bank withdrawal"
      " limits. *Fact-check: No such order exists.*"
  )

with c2:
  st.error(
      "**CRITICAL: Alien Landing**\n\nA video claiming aliens landed in New"
      " Delhi. *Fact-check: Video from a sci-fi movie.*"
  )
  st.warning(
      "**HIGH: Free iPhone Scheme**\n\nLink circulating for free iPhones from"
      " the government. *Fact-check: Phishing scam.*"
  )

with c3:
  st.error(
      "**CRITICAL: Election Rigging**\n\nOld video passed off as recent"
      " election fraud. *Fact-check: Video is 5 years old.*"
  )
  st.warning(
      "**HIGH: Health Cure**\n\nRumour about a specific home remedy curing all"
      " diseases. *Fact-check: Medically false.*"
  )


st.markdown("---")

# --- SECTION 2: 10-DAY HISTORY TABLE ---
st.subheader("📅 Last 10 Days Fake News History")
st.write(
    "A chronological log of major fake news detected by our system over the"
    " last 10 days."
)


# Generating dynamic data for the last 10 days
def generate_history_data():
  data = []
  today = datetime.now()

  # List of fake news templates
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
  ]

  categories = ["Politics", "Health", "Finance", "Entertainment", "Scam"]
  sources = [
      "WhatsApp Forward",
      "Twitter (X)",
      "Facebook",
      "Instagram Reels",
      "Telegram Group",
  ]

  for i in range(10):
    date_str = (today - timedelta(days=i)).strftime("%d-%b-%Y")

    # 2 fake news per day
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
          "Threat Level": severity,
      })
  return pd.DataFrame(data)


df_history = generate_history_data()

# Displaying the table in a professional format
st.dataframe(
    df_history,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Threat Level": st.column_config.TextColumn(
            "Threat Level",
            help="Severity of the fake news",
        )
    },
)

st.markdown("---")

# --- SECTION 3: SEARCH FUNCTIONALITY ---
st.subheader("🔍 Search Fake News Database")
st.write(
    "Search for specific keywords to see if a rumour has been flagged recently."
)

search_query = st.text_input(
    "Enter keyword (e.g., 'election', 'bank', 'deepfake'):"
)

if search_query:
  # Filtering the dataframe
  filtered_df = df_history[
      df_history["Fake News / Rumour"].str.contains(
          search_query, case=False, na=False
      )
  ]

  if not filtered_df.empty:
    st.success(f"Found {len(filtered_df)} results for '{search_query}':")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
  else:
    st.info(
        f"No results found for '{search_query}'. The rumour might be new or"
        " unverified."
    )

st.markdown("---")
st.caption(
    "Note: This is a simulated database for demonstration purposes. Real-time"
    " WhatsApp and Twitter tracking requires paid APIs."
)
