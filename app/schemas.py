from pydantic import BaseModel, Field
from typing import List

from pydantic import BaseModel, Field
from typing import List

class QuestionCreate(BaseModel):
    user_id: str = Field(..., min_length=1)
    question: str = Field(..., min_length=10)

class QuestionUpdate(BaseModel):
    question: str = Field(..., min_length=10)
    
class QuestionResponse(BaseModel):
    id: int
    user_id: str
    question: str
    answer: str
    category: str
    
class TriageRequest(BaseModel):
    symptoms: List[str] = Field(..., min_length=1)

class TriageResponse(BaseModel):
    risk_level: str
    advice: str