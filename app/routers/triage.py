from fastapi import APIRouter
from app.schemas import TriageRequest, TriageResponse

router = APIRouter(prefix="/triage", tags=["triage"])

@router.post("", response_model=TriageResponse) 
def symptoms_check(payload: TriageRequest):
    
    symptoms = payload.symptoms

    for index, value in enumerate(symptoms):
        symptoms[index] = symptoms[index].lower()
    
    risk_level, advice = generate_risk_advice(symptoms)

    return TriageResponse(risk_level=risk_level, advice=advice)


def generate_risk_advice(symptoms:list[str]) -> tuple[str,str]:

    if "chest pain" in symptoms:
        return "high", "Seek immediate medical attention."

    if "fever" in symptoms and "headache" in symptoms:
        return "medium", "Monitor symptoms and seek care if they worsen."

    return "low", "Rest and monitor your condition."