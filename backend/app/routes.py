from fastapi import APIRouter, HTTPException
from app.schemas import UserInput, PredictionResponse
from app.services.predictor import predictor_service
from app.services.clustering import interpret_cluster, get_progress_estimate, get_muscle_gain_estimate
from app.services.recommender import get_dynamic_workout_plan, get_dynamic_meal_plan

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict_plan(user_input: UserInput):
    try:
        results = predictor_service.predict(user_input)
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
        
    bmi = results["bmi"]
    base_cals = results["base_cals"]
    base_protein = results["base_protein"]
    base_carbs = results["base_carbs"]
    base_fat = results["base_fat"]
    pred_weight_change = results["pred_weight_change"]
    
    # Format confidence ranges
    cal_range = f"{int(base_cals * 0.95)} - {int(base_cals * 1.05)}"
    protein_range = f"{int(base_protein * 0.9)} - {int(base_protein * 1.1)}"
    carbs_range = f"{int(base_carbs * 0.9)} - {int(base_carbs * 1.1)}"
    fat_range = f"{int(base_fat * 0.9)} - {int(base_fat * 1.1)}"
    
    # Get recommendation plans
    workout_plan = get_dynamic_workout_plan(user_input.goal.lower(), user_input.activity_level)
    dynamic_meals = get_dynamic_meal_plan(user_input.goal.lower(), user_input.dietary_preference)
    
    # Get cluster interpretation
    cluster_name = interpret_cluster(bmi)
    progress_estimate = get_progress_estimate(user_input.goal, pred_weight_change)
    muscle_estimate = get_muscle_gain_estimate(user_input.goal, pred_weight_change)
    
    return PredictionResponse(
        bmi={
            "value": round(bmi, 1),
            "category": "Normal" if 18.5 <= bmi < 25 else "Overweight" if bmi >= 25 else "Underweight"
        },
        calories=base_cals,
        confidence_ranges={
            "calories": f"{cal_range} kcal",
            "protein": f"{protein_range} g",
            "carbs": f"{carbs_range} g",
            "fat": f"{fat_range} g"
        },
        macros={
            "protein_g": round(base_protein, 1),
            "carbs_g": round(base_carbs, 1),
            "fat_g": round(base_fat, 1)
        },
        workout_plan=workout_plan,
        meal_plan=dynamic_meals,
        progress_estimate=progress_estimate,
        muscle_gain_estimate=muscle_estimate,
        cluster_type=cluster_name,
        explanation_text=results["explanation"],
        similar_user_recommendation=""
    )
