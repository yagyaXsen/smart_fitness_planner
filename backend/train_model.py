import pandas as pd
import numpy as np
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.cluster import KMeans
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.model_selection import train_test_split

def extract_goal(disease_str):
    d = str(disease_str).lower()
    if 'loss' in d: return -1
    if 'gain' in d: return 1
    return 0

def map_activity_level(level_str):
    l = str(level_str).lower()
    if 'extremely' in l: return 1.9
    if 'very' in l: return 1.725
    if 'moderately' in l: return 1.55
    if 'lightly' in l: return 1.375
    return 1.2 # Sedentary default

def calculate_bmr(row):
    # Mifflin-St Jeor Equation
    # Men: (10 × weight in kg) + (6.25 × height in cm) - (5 × age in years) + 5
    # Women: (10 × weight in kg) + (6.25 × height in cm) - (5 × age in years) - 161
    base = (10 * row['Weight']) + (6.25 * row['Height']) - (5 * row['Ages'])
    if row['GenderNum'] == 0: # Male
        return base + 5
    else: # Female
        return base - 161

def main():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'dataset', 'Food_and_Nutrition__.csv')
    print(f"Loading dataset from {csv_path}...")
    
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        print(f"Error: Could not find CSV at {csv_path}")
        return

    print("Engineering features...")
    df['GenderNum'] = df['Gender'].apply(lambda x: 1 if str(x).lower() == 'female' else 0)
    df['GoalNum'] = df['Disease'].apply(extract_goal)
    df['ActivityMult'] = df['Activity Level'].apply(map_activity_level)
    df['BMI'] = df['Weight'] / ((df['Height'] / 100) ** 2)
    df['BMR'] = df.apply(calculate_bmr, axis=1)
    df['TDEE'] = df['BMR'] * df['ActivityMult']
    
    # Synthetic target for progress prediction: expected weekly weight change
    # If calories < TDEE, weight loss (negative). If calories > TDEE, weight gain (positive).
    # roughly 7700 kcal deficit = 1kg weight loss. Weekly deficit = (Calories - TDEE) * 7
    df['Target_Weight_Change'] = ((df['Calories'] - df['TDEE']) * 7) / 7700.0
    
    # --- 1. Multi-Output Regression Model ---
    features = ['GenderNum', 'Ages', 'Height', 'Weight', 'BMI', 'BMR', 'ActivityMult', 'GoalNum']
    targets = ['Calories', 'Protein', 'Carbohydrates', 'Fat']
    
    X = df[features]
    y = df[targets]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Model Comparison
    models_to_compare = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42)
    }
    
    print("\n--- Model Comparison (Multi-Output Regression) ---")
    best_model_name = ""
    best_r2 = -float('inf')
    best_model = None
    
    for name, model in models_to_compare.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        
        print(f"{name}: R2 Score = {r2:.4f}, MAE = {mae:.4f}")
        
        if r2 > best_r2:
            best_r2 = r2
            best_model_name = name
            best_model = model
            
    print(f"Selected Best Model: {best_model_name}")
    
    # Train the best model on full dataset
    final_rf = best_model
    final_rf.fit(X, y)
    
    feature_importances = None
    if hasattr(final_rf, 'feature_importances_'):
        feature_importances = dict(zip(features, final_rf.feature_importances_))
    
    # --- 2. User Segmentation (KMeans) ---
    print("\n--- Training KMeans Clustering ---")
    cluster_features = ['Height', 'Weight', 'BMI']
    X_cluster = df[cluster_features]
    
    cluster_scaler = StandardScaler()
    X_cluster_scaled = cluster_scaler.fit_transform(X_cluster)
    
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df['Cluster'] = kmeans.fit_predict(X_cluster_scaled)
    print("KMeans training completed.")
    
    # --- 3. Progress Prediction Model ---
    print("\n--- Training Progress Prediction Model ---")
    prog_features = ['Calories', 'GoalNum', 'Weight', 'ActivityMult']
    X_prog = df[prog_features]
    y_prog = df['Target_Weight_Change']
    
    progress_model = LinearRegression()
    progress_model.fit(X_prog, y_prog)
    print("Progress prediction model trained.")
    
    # --- 4. Nearest Neighbors (for Meal Suggestions) ---
    nn_scaler = StandardScaler()
    X_nn_scaled = nn_scaler.fit_transform(X)
    nn_model = NearestNeighbors(n_neighbors=1, algorithm='auto')
    nn_model.fit(X_nn_scaled)
    
    lookup_df = df[['Breakfast Suggestion', 'Lunch Suggestion', 'Dinner Suggestion', 'Snack Suggestion']]
    
    # Save all artifacts
    print("\nSaving models to models.pkl...")
    joblib.dump({
        'rf_model': final_rf,
        'rf_features': features,
        'feature_importances': feature_importances,
        'cluster_model': kmeans,
        'cluster_scaler': cluster_scaler,
        'cluster_features': cluster_features,
        'progress_model': progress_model,
        'progress_features': prog_features,
        'nn_model': nn_model,
        'nn_scaler': nn_scaler,
        'lookup_df': lookup_df
    }, 'models.pkl')
    
    print("Training complete and models saved successfully!")

if __name__ == "__main__":
    main()
