from fastapi import FastAPI
from app.routers.questions import router as question_router
from app.routers.triage import router as triage_router

app = FastAPI(description="symptom API") 

app.include_router(question_router)              
app.include_router(triage_router)    