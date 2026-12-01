import google.generativeai as genai


def verify_news_with_ai(user_claim, live_news_titles, api_key):
  if not api_key:
    return "API Key missing. Please enter it in Settings."

  genai.configure(api_key=api_key)
  # Yahan humne naya model use kiya hai
  model = genai.GenerativeModel("gemini-2.0-flash")

  prompt = f"""
    You are an expert Fact Checker. 
    User Claim: "{user_claim}"
    Live News Headlines from Trusted Sources: {live_news_titles}
    
    Analyze if the User Claim is supported by the Live News. 
    If supported, output: "VERDICT: REAL. Explanation: [Brief explanation]"
    If not supported, output: "VERDICT: FAKE/UNVERIFIED. Explanation: [Brief explanation]"
    Keep it very concise.
    """

  try:
    response = model.generate_content(prompt)
    return (
        response.text.strip()
        if getattr(response, "text", None)
        else (
            "VERDICT: FAKE/UNVERIFIED. Explanation: No clear response returned"
            " by AI."
        )
    )
  except Exception as e:
    return f"AI Error: {str(e)}"
