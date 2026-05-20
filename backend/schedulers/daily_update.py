from services.news_service import fetch_wind_news

if __name__ == "__main__":
    news = fetch_wind_news()
    print(f"Fetched {len(news)} articles")