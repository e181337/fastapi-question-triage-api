from fastapi import APIRouter, HTTPException
from app.schemas import QuestionCreate, QuestionResponse, QuestionUpdate
from app.db import questions_db

router = APIRouter(prefix="/questions", tags=["questions"])

@router.put("/{question_id}", response_model=QuestionResponse)
def update_question_db(question_id: int, payload: QuestionUpdate):

    for question in questions_db:
        if question["id"] == question_id:
            question["question"] = payload.question
            return question
    
    raise HTTPException(status_code=404, detail="Question not found")

@router.get("/", response_model=list[QuestionResponse])
def get_db():
    return questions_db

@router.get("/{question_id}", response_model=QuestionResponse)
def get_question(question_id: int):
    for question in questions_db:
        if question["id"] == question_id:
            return question
    raise HTTPException(status_code=404, detail="Question not found")

@router.post("/", response_model=QuestionResponse)
def create_question(payload: QuestionCreate):

    id = len(questions_db) + 1
    user_id = payload.user_id
    question = payload.question
    answer =  "default answer"
    category = "general"

    question_return = QuestionResponse(id=id, 
                            user_id=user_id,
                            question=question, 
                            answer=answer, 
                            category=category)
    
    new_dict = {"id" : id, 
            "user_id" : user_id,
            "question" : question,
            "answer" : answer, 
            "category" : category}
    questions_db.append(new_dict)
    
    return question_return

@router.delete("/{question_id}")
def delete_question(question_id: int):
    for index, question in enumerate(questions_db):
        if question["id"] == question_id:
            questions_db.pop(index)
            return {"message": "Question deleted successfully"}

    raise HTTPException(status_code=404, detail="Question not found")


