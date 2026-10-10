from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.services.analyzer import analyze_idea


# Create FastAPI application
app = FastAPI(
    title="InnovationOS",
    description="AI Innovation Intelligence Platform",
    version="1.0"
)


# Enable CORS
# This allows the frontend to communicate with the FastAPI backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request data model
class IdeaRequest(BaseModel):
    title: str
    description: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to InnovationOS"
    }


# Analyze innovation idea
@app.post("/analyze")
def analyze(request: IdeaRequest):

    result = analyze_idea(
        request.title,
        request.description
    )

    return result