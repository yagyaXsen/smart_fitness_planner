from pydantic import BaseModel, Field
from typing import Dict, Any, List

class UserInput(BaseModel):
    height: float = Field(..., gt=50, lt=250, description="Height in cm")
    weight: float = Field(..., gt=10, lt=300, description="Weight in kg")
    age: int = Field(..., gt=10, lt=100, description="Age in years")
    gender: str
    goal: str
    activity_level: str = "Moderately Active"
    dietary_preference: str = "Non-Vegetarian"

class PredictionResponse(BaseModel):
    bmi: Dict[str, Any]
    calories: float
    confidence_ranges: Dict[str, str]
    macros: Dict[str, float]
    workout_plan: List[Dict[str, Any]]
    meal_plan: Dict[str, List[Dict[str, Any]]]
    progress_estimate: str
    muscle_gain_estimate: str
    cluster_type: str
    explanation_text: str
    similar_user_recommendation: str
