import google.generativeai as genai
from PIL import Image
import streamlit as st

st.title("🖼️ Image Authenticity Verifier")
st.write(
    "Upload any suspicious image (e.g., WhatsApp forward, deepfake photo) and"
    " our AI will analyze it."
)

uploaded_file = st.file_uploader(
    "Choose an image...", type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
  image = Image.open(uploaded_file)
  st.image(image, caption="Uploaded Image", use_container_width=True)

  if st.button("🔍 Verify Image Authenticity", use_container_width=True):
    api_key = st.session_state.get("gemini_key", "")

    if not api_key:
      st.error("⚠️ Please enter your Gemini API Key in the left sidebar first!")
    else:
      with st.spinner("AI Vision Model is analyzing the image..."):
        try:
          genai.configure(api_key=api_key)
          # Yahan bhi naya model use kiya hai
          model = genai.GenerativeModel("gemini-2.0-flash")

          prompt = """
                    Analyze this image carefully. Is it a real photo, an AI-generated image (deepfake), or photoshopped? 
                    Look for signs like weird fingers, blurry text, unnatural lighting, or background inconsistencies.
                    Provide your answer strictly in this format:
                    VERDICT: [REAL / FAKE / EDITED]
                    REASON: [Explain in 2-3 lines what you found]
                    """

          response = model.generate_content([prompt, image])
          result = (
              response.text.strip()
              if getattr(response, "text", None)
              else "VERDICT: EDITED\nREASON: AI returned an empty response."
          )

          st.markdown("### 🤖 AI Vision Report:")
          if "REAL" in result.upper() and "FAKE" not in result.upper():
            st.success(result)
            st.info(
                "This image appears to be authentic based on visual analysis."
            )
          else:
            st.error(result)
            st.warning(
                "This image might be manipulated or AI-generated. Be careful"
                " before sharing!"
            )

        except Exception as e:
          st.error(f"Error analyzing image: {str(e)}")
