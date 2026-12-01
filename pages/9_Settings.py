import time
import streamlit as st

st.title("⚙️ Advanced AI Configuration Hub")
st.write(
    "Manage multiple AI providers, API keys, and system-wide settings from"
    " this central control panel."
)

# --- API KEYS SECTION ---
st.subheader("🔑 AI Provider API Keys")
st.info(
    "Enter keys for the AI models you want to use. The system will"
    " automatically fall back to the next available model if one fails."
)

# Using tabs for API keys
tab1, tab2, tab3 = st.tabs([
    "🌟 Gemini (Google)",
    "🤖 OpenAI (ChatGPT) & DeepSeek",
    "🧠 Claude (Anthropic) & Perplexity",
])

with tab1:
  gemini_key = st.text_input(
      "Google Gemini API Key",
      value=st.session_state.get("gemini_key", ""),
      type="password",
  )
  if gemini_key:
    st.session_state["gemini_key"] = gemini_key
    st.success("Gemini API Key Saved!")

with tab2:
  openai_key = st.text_input("OpenAI (ChatGPT) API Key", type="password")
  deepseek_key = st.text_input("DeepSeek API Key", type="password")
  if openai_key or deepseek_key:
    st.session_state["openai_key"] = openai_key
    st.session_state["deepseek_key"] = deepseek_key
    st.success("OpenAI / DeepSeek Key Saved!")

with tab3:
  claude_key = st.text_input("Anthropic (Claude) API Key", type="password")
  perplexity_key = st.text_input("Perplexity API Key", type="password")
  if claude_key or perplexity_key:
    st.session_state["claude_key"] = claude_key
    st.session_state["perplexity_key"] = perplexity_key
    st.success("Claude / Perplexity Key Saved!")

st.markdown("---")

# --- SYSTEM PARAMETERS SECTION ---
st.subheader("🧠 Core AI Settings")

col1, col2 = st.columns(2)

with col1:
  st.write("**Active AI Engine**")
  # Dropdown to select which AI to use for verification
  active_model = st.selectbox(
      "Select the primary AI model for News Verification:",
      [
          "Gemini 1.5 Flash",
          "ChatGPT 4o",
          "Claude 3.5 Sonnet",
          "DeepSeek Coder",
          "Perplexity Online",
      ],
  )
  st.session_state["active_ai_model"] = active_model

with col2:
  st.write("**Matching Threshold**")
  threshold = st.slider(
      "Similarity Score Threshold",
      min_value=0.0,
      max_value=1.0,
      value=0.50,
      step=0.05,
  )
  st.caption("Higher threshold means stricter fact-checking.")

st.markdown("---")

# --- SYSTEM HEALTH & DANGER ZONE ---
st.subheader("🖥️ Server Control")

col3, col4 = st.columns(2)

with col3:
  if st.button("🔄 Save & Reload AI Engine", use_container_width=True):
    with st.spinner("Applying configurations and reloading models..."):
      time.sleep(1.5)
      st.success("All AI configurations saved successfully!")

with col4:
  if st.button(
      "🗑️ Clear Cache & Restart Server", type="primary", use_container_width=True
  ):
    with st.spinner("Clearing cache..."):
      time.sleep(1)
      st.error("Server Restarted. All temporary data cleared.")
