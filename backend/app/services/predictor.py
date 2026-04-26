import os
import joblib
import pandas as pd
from typing import Dict, Any

from backend.app.schemas import UserInput
from backend.app.ml.preprocess import calculate_bmr, map_activity_level, extract_goal

class PredictorService:
    def __init__(self):
        self.models = {}
        self.load_models()
        
    def load_models(self):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        model_path = os.path.join(base_dir, 'models', 'model.pkl')
        cluster_path = os.path.join(base_dir, 'models', 'cluster.pkl')
        
        try:
            self.models['regression'] = joblib.load(model_path)
            self.models['clustering'] = joblib.load(cluster_path)
            print("Pre-trained models loaded successfully in PredictorService!")
        except FileNotFoundError:
            print(f"WARNING: Could not find model files. Please run train.py and cluster.py first.")
            
    def get_explanation(self, activity_mult: float, goal: str) -> str:
        explanation_parts = []
        if activity_mult >= 1.55:
            explanation_parts.append("Higher activity level increased your total calorie needs")
        elif activity_mult <= 1.375:
            explanation_parts.append("Lower activity level reduced your total calorie needs")
            
        if goal.lower() == 'loss':
            explanation_parts.append("Fat loss goal heavily reduced calorie intake and adjusted macros")
        elif goal.lower() == 'gain':
            explanation_parts.append("Muscle gain goal increased overall calorie intake")
            
        if explanation_parts:
            return " • ".join(explanation_parts) + "."
        return "Predictions generated based on your full physical profile."

    def predict(self, user_input: UserInput) -> Dict[str, Any]:
        if not self.models:
            raise ValueError("Models are not loaded.")
            
        # Feature Engineering
        gender_num = 1 if user_input.gender.lower() == 'female' else 0
        goal_num = extract_goal(user_input.goal)
        bmi = user_input.weight / ((user_input.height / 100) ** 2)
        bmr = calculate_bmr(user_input.weight, user_input.height, user_input.age, gender_num)
        activity_mult = map_activity_level(user_input.activity_level)
        
        features = [[gender_num, user_input.age, user_input.height, user_input.weight, bmi, bmr, activity_mult, goal_num]]
        
        # 1. Multi-Output Regression
        rf_pipeline = self.models['regression']['pipeline']
        features_df = pd.DataFrame(features, columns=self.models['regression']['features'])
        predictions = rf_pipeline.predict(features_df)[0]
        
        base_cals = predictions[0]
        base_protein = predictions[1]
        base_carbs = predictions[2]
        base_fat = predictions[3]
        
        # 2. Progress Prediction
        progress_pipeline = self.models['regression']['progress_pipeline']
        prog_features_df = pd.DataFrame([[base_cals, goal_num, user_input.weight, activity_mult]], columns=self.models['regression']['progress_features'])
        pred_weight_change = progress_pipeline.predict(prog_features_df)[0]
        
        # 3. Clustering
        cluster_pipeline = self.models['clustering']['pipeline']
        cluster_features = pd.DataFrame([[user_input.height, user_input.weight, bmi]], columns=self.models['clustering']['features'])
        cluster_id = int(cluster_pipeline.predict(cluster_features)[0])
        
        # Format output
        explanation = self.get_explanation(activity_mult, user_input.goal)
        
        return {
            "bmi": bmi,
            "base_cals": base_cals,
            "base_protein": base_protein,
            "base_carbs": base_carbs,
            "base_fat": base_fat,
            "pred_weight_change": pred_weight_change,
            "cluster_id": cluster_id,
            "explanation": explanation
        }

predictor_service = PredictorService()
