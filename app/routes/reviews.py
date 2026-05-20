from fastapi import APIRouter
from app.database import supabase
from pydantic import BaseModel

router = APIRouter()

class Review(BaseModel):
    name: str
    role: str
    rating: int
    text: str

@router.get("/reviews")
def get_reviews():
    response = supabase.table("reviews").select("*").order("created_at", desc=True).execute()
    return response.data

@router.post("/reviews")
def add_review(review: Review):
    response = supabase.table("reviews").insert({
        "name": review.name,
        "role": review.role,
        "rating": review.rating,
        "text": review.text,
    }).execute()
    return response.data
