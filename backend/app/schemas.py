from pydantic import BaseModel
from typing import Dict, Any, List

class UserInput(BaseModel):
    height: float
    weight: float
    age: int
    gender: str
    goal: str
    activity_level: str = "Moderately Active"

class PredictionResponse(BaseModel):
    bmi: Dict[str, Any]
    calories: float
    confidence_ranges: Dict[str, str]
    macros: Dict[str, float]
    workout_plan: List[Dict[str, Any]]
    meal_plan: Dict[str, List[Dict[str, Any]]]
    progress_estimate: str
    cluster_type: str
    explanation_text: str
    similar_user_recommendation: str
