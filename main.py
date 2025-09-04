from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from routes.routes import router as ai_router
import os

# Load environment variables
load_dotenv()

app = FastAPI()

CHATBOT_FRONTEND_URL = os.getenv("CHATBOT_FRONTEND_URL")

# Allow requests from React frontend (Vite dev server on 5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[CHATBOT_FRONTEND_URL],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ai_router)