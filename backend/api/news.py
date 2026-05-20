from fastapi import APIRouter
from services.news_service import fetch_wind_news

router = APIRouter(prefix="/api/news")

@router.get("")
def get_news():
    return fetch_wind_news()