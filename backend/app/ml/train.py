import pandas as pd
import os
import joblib
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

from backend.app.ml.preprocess import extract_goal, map_activity_level, calculate_bmr
from backend.app.ml.evaluate import evaluate_models, save_metrics_and_plot

def main():
    # Construct paths relative to this script
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    root_dir = os.path.join(base_dir, '..')
    csv_path = os.path.join(root_dir, 'data', 'dataset.csv')
    models_dir = os.path.join(base_dir, 'models')
    results_dir = os.path.join(root_dir, 'results')
    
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
    df['BMR'] = df.apply(lambda row: calculate_bmr(row['Weight'], row['Height'], row['Ages'], row['GenderNum']), axis=1)
    df['TDEE'] = df['BMR'] * df['ActivityMult']
    df['Target_Weight_Change'] = ((df['Calories'] - df['TDEE']) * 7) / 7700.0
    
    features = ['GenderNum', 'Ages', 'Height', 'Weight', 'BMI', 'BMR', 'ActivityMult', 'GoalNum']
    targets = ['Calories', 'Protein', 'Carbohydrates', 'Fat']
    
    X = df[features]
    y = df[targets]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("\n--- Model Comparison (Multi-Output Regression) ---")
    pipelines = {
        "Linear Regression": Pipeline([
            ('scaler', StandardScaler()),
            ('regressor', LinearRegression())
        ]),
        "Random Forest": Pipeline([
            ('scaler', StandardScaler()),
            ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
        ])
    }
    
    # Train test and evaluate
    for name, p in pipelines.items():
        p.fit(X_train, y_train)
        
    metrics, best_name, best_pipeline, y_pred_best = evaluate_models(pipelines, X_test, y_test)
    
    print(f"Selected Best Model: {best_name}")
    print("Training final model on entire dataset...")
    best_pipeline.fit(X, y)
    
    # Extract feature importances if Random Forest
    feature_importances = None
    regressor = best_pipeline.named_steps['regressor']
    if hasattr(regressor, 'feature_importances_'):
        feature_importances = dict(zip(features, regressor.feature_importances_))
        
    # Extra Progress Model
    progress_features = ['Calories', 'GoalNum', 'Weight', 'ActivityMult']
    progress_pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('regressor', LinearRegression())
    ])
    progress_pipeline.fit(df[progress_features], df['Target_Weight_Change'])
    
    # Save the Models
    os.makedirs(models_dir, exist_ok=True)
    pkl_path = os.path.join(models_dir, 'model.pkl')
    joblib.dump({
        'pipeline': best_pipeline,
        'features': features,
        'feature_importances': feature_importances,
        'progress_pipeline': progress_pipeline,
        'progress_features': progress_features
    }, pkl_path)
    print(f"Model saved to {pkl_path}")
    
    # Save metrics and plot
    y_test_cals = y_test['Calories'].values
    y_pred_cals = y_pred_best[:, 0]
    save_metrics_and_plot(metrics, y_test_cals, y_pred_cals, best_name, results_dir)
    print("Metrics and plots saved.")

if __name__ == "__main__":
    main()
