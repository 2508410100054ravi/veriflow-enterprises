import urllib.parse
from bs4 import BeautifulSoup
import requests


def fetch_news(query, num_results=5):
  url = f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}&hl=en-IN&gl=IN&ceid=IN:en"
  headers = {"User-Agent": "Mozilla/5.0"}
  try:
    res = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(res.content, features="xml")
    items = soup.find_all("item")
    results = []
    for item in items[:num_results]:
      results.append({
          "title": item.title.text,
          "link": item.link.text,
          "source": item.source.text if item.source else "Google News",
          "date": item.pubDate.text[:16],
      })
    return results
  except Exception:
    return []


def get_category_news(category):
  # Ab hum direct Google ki category feeds use kar rahe hain taaki mix-up na ho
  cat_map = {
      "India": "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en",
      "World": "https://news.google.com/rss/headlines/section/topic/WORLD?hl=en-IN&gl=IN&ceid=IN:en",
      "Business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-IN&gl=IN&ceid=IN:en",
      "Technology": "https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-IN&gl=IN&ceid=IN:en",
      "Entertainment": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=en-IN&gl=IN&ceid=IN:en",
      "Sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=en-IN&gl=IN&ceid=IN:en",
      "Science": "https://news.google.com/rss/headlines/section/topic/SCIENCE?hl=en-IN&gl=IN&ceid=IN:en",
      "Health": "https://news.google.com/rss/headlines/section/topic/HEALTH?hl=en-IN&gl=IN&ceid=IN:en",
      "Education": "https://news.google.com/rss/search?q=education+india&hl=en-IN&gl=IN&ceid=IN:en",
      "Crime": (
          "https://news.google.com/rss/search?q=crime+india&hl=en-IN&gl=IN&ceid=IN:en"
      ),
  }

  # Agar list me category nahi hai, toh default India news fetch karo
  url = cat_map.get(category, cat_map["India"])
  headers = {"User-Agent": "Mozilla/5.0"}

  try:
    res = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(res.content, features="xml")
    items = soup.find_all("item")
    # Ab hum 10 news return kar rahe hain
    return [
        {
            "title": i.title.text,
            "link": i.link.text,
            "source": i.source.text if i.source else "Google News",
        }
        for i in items[:10]
    ]
  except Exception:
    return []
