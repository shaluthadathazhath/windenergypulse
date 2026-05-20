import os
import requests

NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

def fetch_wind_news():
    url = (
        "https://newsapi.org/v2/everything?"
        "q=wind%20energy%20OR%20wind%20turbine"
        "&language=en"
        "&sortBy=publishedAt"
        f"&apiKey={NEWSAPI_KEY}"
    )

    response = requests.get(url, timeout=30)
    data = response.json()

    articles = []

    for article in data.get("articles", [])[:20]:
        articles.append({
            "title": article.get("title"),
            "summary": article.get("description"),
            "source": article.get("source", {}).get("name"),
            "url": article.get("url"),
            "publishedAt": article.get("publishedAt"),
            "image": article.get("urlToImage")
        })

    return articles