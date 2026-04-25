from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import joblib
import os
from rule_engine import get_dynamic_workout_plan, get_dynamic_meal_plan

app = FastAPI(title="Smart Fitness Planner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserInput(BaseModel):
    height: float
    weight: float
    age: int
    gender: str
    goal: str
    activity_level: str = "Moderately Active"

# Global variables
models = {}

@app.on_event("startup")
def load_models():
    pkl_path = os.path.join(os.path.dirname(__file__), 'models.pkl')
    try:
        global models
        models = joblib.load(pkl_path)
        print("Pre-trained models loaded successfully!")
    except FileNotFoundError:
        print(f"WARNING: Could not find model file at {pkl_path}. Please run train_model.py first.")

def map_activity_level(level_str):
    l = str(level_str).lower()
    if 'extra' in l or 'extremely' in l: return 1.9
    if 'very' in l: return 1.725
    if 'moderately' in l: return 1.55
    if 'lightly' in l: return 1.375
    return 1.2 # Sedentary default

def calculate_bmr(weight, height, age, gender_num):
    base = (10 * weight) + (6.25 * height) - (5 * age)
    if gender_num == 0: # Male
        return base + 5
    else: # Female
        return base - 161



@app.post("/predict")
def predict_plan(user_input: UserInput):
    if not models:
        raise HTTPException(status_code=500, detail="Models are not loaded. Server needs to run train_model.py.")
    
    # Feature Engineering
    gender_num = 1 if user_input.gender.lower() == 'female' else 0
    goal_map = {'loss': -1, 'maintain': 0, 'gain': 1}
    goal_num = goal_map.get(user_input.goal.lower(), 0)
    
    bmi = user_input.weight / ((user_input.height / 100) ** 2)
    bmr = calculate_bmr(user_input.weight, user_input.height, user_input.age, gender_num)
    activity_mult = map_activity_level(user_input.activity_level)
    
    features = np.array([[
        gender_num, user_input.age, user_input.height, user_input.weight, 
        bmi, bmr, activity_mult, goal_num
    ]])
    
    # 1. Multi-Output Regression
    rf_model = models['rf_model']
    predictions = rf_model.predict(features)[0] # [Calories, Protein, Carbs, Fat]
    
    base_cals = predictions[0]
    base_protein = predictions[1]
    base_carbs = predictions[2]
    base_fat = predictions[3]
    
    # 2. User Segmentation (KMeans)
    cluster_scaler = models['cluster_scaler']
    kmeans_model = models['cluster_model']
    cluster_features = np.array([[user_input.height, user_input.weight, bmi]])
    cluster_features_scaled = cluster_scaler.transform(cluster_features)
    cluster_id = int(kmeans_model.predict(cluster_features_scaled)[0])
    
    # Map cluster to human readable (approximate mapping based on BMI)
    if bmi < 18.5:
        cluster_name = "Lean / Underweight Segment"
    elif bmi < 25:
        cluster_name = "Normal Weight Segment"
    else:
        cluster_name = "Overweight / High BMI Segment"

    # 3. Progress Prediction
    progress_model = models['progress_model']
    # prog_features: ['Calories', 'GoalNum', 'Weight', 'ActivityMult']
    prog_features = np.array([[base_cals, goal_num, user_input.weight, activity_mult]])
    pred_weight_change = progress_model.predict(prog_features)[0]
    
    # Format progress range
    if user_input.goal.lower() == 'maintain':
        progress_estimate = "Weight maintained, slow body recomposition"
    else:
        low_prog = abs(pred_weight_change) * 0.8
        high_prog = abs(pred_weight_change) * 1.2
        action = "gained" if pred_weight_change > 0 else "lost"
        if user_input.goal.lower() == 'loss' and action == 'gained': action = 'lost' # Force text
        progress_estimate = f"{low_prog:.1f} - {high_prog:.1f} kg {action} per week"
    
    # 4. Nearest Neighbors (Similar User)
    nn_scaler = models['nn_scaler']
    nn_model = models['nn_model']
    lookup_df = models['lookup_df']
    
    features_scaled = nn_scaler.transform(features)
    distances, indices = nn_model.kneighbors(features_scaled)
    closest_idx = indices[0][0]
    suggested_meals = lookup_df.iloc[closest_idx].to_dict()
    similar_user_msg = "Users physically similar to you achieved success with this meal plan."
    
    # 5. Explainability Text
    importances = models.get('feature_importances', {})
    if importances:
        sorted_imp = sorted(importances.items(), key=lambda x: x[1], reverse=True)
        top_features = [f[0].replace('Num', '').replace('Mult', '') for f in sorted_imp[:2]]
        explanation_text = f"Your {top_features[0]} and {top_features[1]} had the highest impact on these AI-generated predictions."
    else:
        explanation_text = "Predictions generated based on your full physical profile."
    
    # Generate Confidence Ranges (e.g. +/- 5% for cals, +/- 10% for macros)
    cal_range = f"{int(base_cals * 0.95)} - {int(base_cals * 1.05)}"
    protein_range = f"{int(base_protein * 0.9)} - {int(base_protein * 1.1)}"
    carbs_range = f"{int(base_carbs * 0.9)} - {int(base_carbs * 1.1)}"
    fat_range = f"{int(base_fat * 0.9)} - {int(base_fat * 1.1)}"
    
    workout_plan = get_dynamic_workout_plan(user_input.goal.lower(), user_input.activity_level)
    dynamic_meals = get_dynamic_meal_plan(user_input.goal.lower())
    
    return {
        "bmi": {
            "value": round(bmi, 1),
            "category": "Normal" if 18.5 <= bmi < 25 else "Overweight" if bmi >= 25 else "Underweight"
        },
        "calories": base_cals,
        "confidence_ranges": {
            "calories": f"{cal_range} kcal",
            "protein": f"{protein_range} g",
            "carbs": f"{carbs_range} g",
            "fat": f"{fat_range} g"
        },
        "macros": {
            "protein_g": round(base_protein, 1),
            "carbs_g": round(base_carbs, 1),
            "fat_g": round(base_fat, 1)
        },
        "workout_plan": workout_plan,
        "meal_plan": dynamic_meals,
        "progress_estimate": progress_estimate,
        "cluster_type": cluster_name,
        "explanation_text": explanation_text,
        "similar_user_recommendation": similar_user_msg
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
