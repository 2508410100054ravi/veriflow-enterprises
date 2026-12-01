import streamlit as st

st.set_page_config(page_title="About VeriFlow", page_icon="ℹ️", layout="wide")

# Hero Section
st.markdown(
    """
    <div style="background-color: #1e293b; padding: 30px; border-radius: 10px; border-left: 5px solid #38bdf8; margin-bottom: 20px;">
        <h1 style="color: #38bdf8; margin-bottom: 10px;">ℹ️ About VeriFlow Enterprise</h1>
        <h3 style="color: #cbd5e1; margin-top: 0;">The Ultimate Misinformation Defense System</h3>
        <p style="color: #94a3b8; font-size: 16px;">
            VeriFlow is a state-of-the-art, multi-page web application designed to combat fake news using live web scraping, NLP, and advanced AI integration.
        </p>
    </div>
""",
    unsafe_allow_html=True,
)

# 3 Columns for Core Values
col1, col2, col3 = st.columns(3)

with col1:
  st.markdown(
      """
    <div style="background-color: #0f172a; padding: 20px; border-radius: 8px; text-align: center; height: 150px;">
        <h2 style="color: #10b981;">🚀</h2>
        <h4 style="color: white;">High Performance</h4>
        <p style="color: #94a3b8; font-size: 14px;">Fetches live data from global servers in milliseconds using optimized web scrapers.</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

with col2:
  st.markdown(
      """
    <div style="background-color: #0f172a; padding: 20px; border-radius: 8px; text-align: center; height: 150px;">
        <h2 style="color: #38bdf8;">🤖</h2>
        <h4 style="color: white;">AI-Powered</h4>
        <p style="color: #94a3b8; font-size: 14px;">Leverages the Google Gemini API for deep semantic analysis and fact-checking.</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

with col3:
  st.markdown(
      """
    <div style="background-color: #0f172a; padding: 20px; border-radius: 8px; text-align: center; height: 150px;">
        <h2 style="color: #f59e0b;">🛡️</h2>
        <h4 style="color: white;">Transparent</h4>
        <p style="color: #94a3b8; font-size: 14px;">Provides verified source links for every claim, ensuring 100% transparency.</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

st.markdown("<br>", unsafe_allow_html=True)

# Technical Stack Section
st.subheader("🛠️ Technical Architecture & Stack")
st.markdown("---")

col_tech1, col_tech2 = st.columns(2)

with col_tech1:
  st.markdown("""
    **Frontend & UI:**
    *   Framework: Streamlit (Python)
    *   Styling: Custom CSS
    *   Data Visualization: Plotly, Pandas
    
    **Backend & Logic:**
    *   Language: Python 3.10+
    *   Web Scraping: BeautifulSoup4, Requests
    *   Parsing: lxml
    """)

with col_tech2:
  st.markdown("""
    **AI & NLP Engine:**
    *   Core AI: Google Gemini 1.5 Flash API
    *   Text Processing: `re` (Regex), `difflib` (Sequence Matcher)
    
    **Deployment & Storage:**
    *   Cloud Platform: Streamlit Community Cloud
    *   Version Control: Git & GitHub
    """)

st.markdown("---")

# Developer Info & Version
st.subheader("👨‍💻 Product Information")
c_info1, c_info2, c_info3 = st.columns(3)

with c_info1:
  st.write("**Developed By:**")
  st.info("Ravi Shankar Gupta\n\n*(Roll No: 2508410100054)*")

with c_info2:
  st.write("**Department:**")
  st.info("Computer Science & Engineering\n\n*(B.Tech 2026-27)*")

with c_info3:
  st.write("**Version:**")
  st.success("**VeriFlow Core v1.0.0**\n\n*(Production Ready)*")

st.caption(
    "© 2026 VeriFlow Enterprises. All rights reserved. Built with ❤️ using"
    " Python and Streamlit."
)
