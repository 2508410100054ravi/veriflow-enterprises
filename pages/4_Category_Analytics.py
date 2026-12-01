import time
import streamlit as st
from utils.analytics import get_live_category_chart, get_ratio_chart
from utils.scraper import get_category_news

st.title("📈 Live Category Analytics")
st.write(
    "This dashboard dynamically fetches today's live news volume from across"
    " the internet. It updates automatically."
)

# Live Chart Loading
with st.spinner("Fetching live data from news servers..."):
  time.sleep(1)  # Thoda delay taaki 'loading' ka feel aaye
  live_chart = get_live_category_chart()

# Render Chart
st.plotly_chart(live_chart, use_container_width=True)

st.markdown("---")

# Niche ka live news section
st.subheader("📰 Explore Live News by Category")
cat = st.selectbox(
    "Select a Category to read current news:",
    ["Sports", "Politics", "Cinema", "Crime", "Education", "Business"],
)

news = get_category_news(cat)
if news:
  for n in news:
    st.markdown(f"- [{n['title']}]({n['link']})")
else:
  st.info("No live news found for this category right now.")
