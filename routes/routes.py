from fastapi import APIRouter, HTTPException, status
from dotenv import load_dotenv
import google.generativeai as genai
import os
from schemas.schemas import RequestBody

router = APIRouter(
    prefix="/katush/generate",
    tags=["Katush Assistant"]
)

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

@router.post("/api/generate")
async def generate_text(body: RequestBody):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(body.dict())
        return {"text": response.text}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=str(e)
        )