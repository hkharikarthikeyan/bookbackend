from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.reviews import router as reviews_router
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(reviews_router, prefix="/api")

@app.get("/")
def health_check():
    return {"status": "ok"}
