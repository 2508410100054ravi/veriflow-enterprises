import streamlit as st
from utils.analytics import get_category_chart
from utils.scraper import get_category_news

st.title("📈 Category Analytics")
st.write(
    "Analyze news distribution and fake news trends across different"
    " categories."
)

st.plotly_chart(get_category_chart(), use_container_width=True)

st.markdown("---")
st.subheader("📰 Live News by Category")
cat = st.selectbox(
    "Select a Category to fetch live news:",
    ["Sports", "Politics", "Cinema", "Crime", "Education", "Business"],
)

news = get_category_news(cat)
if news:
    for n in news:
        st.markdown(f"- [{n['title']}]({n['link']})")
else:
    st.info("No live news found for this category right now.")
