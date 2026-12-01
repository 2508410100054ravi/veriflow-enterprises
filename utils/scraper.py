import requests
from bs4 import BeautifulSoup
import urllib.parse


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
    # Google News has specific RSS feeds for categories
    cat_map = {
        "Sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=en-IN&gl=IN&ceid=IN:en",
        "Politics": "https://news.google.com/rss/headlines/section/topic/POLITICS?hl=en-IN&gl=IN&ceid=IN:en",
        "Cinema": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=en-IN&gl=IN&ceid=IN:en",
        "Crime": "https://news.google.com/rss/search?q=crime+india&hl=en-IN&gl=IN&ceid=IN:en",
        "Education": "https://news.google.com/rss/search?q=education+india&hl=en-IN&gl=IN&ceid=IN:en",
        "Business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-IN&gl=IN&ceid=IN:en",
    }
    url = cat_map.get(category, cat_map["Politics"])
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        res = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(res.content, features="xml")
        items = soup.find_all("item")
        return [{"title": i.title.text, "link": i.link.text} for i in items[:10]]
    except Exception:
        return []
