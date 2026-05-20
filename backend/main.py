from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.news import router as news_router

app = FastAPI(title="WindIntel Global API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(news_router)

@app.get("/")
def root():
    return {"status": "WindIntel Global API running"}