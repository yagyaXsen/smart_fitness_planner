import pandas as pd
import os
import joblib
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    root_dir = os.path.join(base_dir, '..')
    csv_path = os.path.join(root_dir, 'data', 'dataset.csv')
    models_dir = os.path.join(base_dir, 'models')
    
    print(f"Loading dataset from {csv_path} for clustering...")
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        print(f"Error: Could not find CSV at {csv_path}")
        return

    if 'BMI' not in df.columns:
        df['BMI'] = df['Weight'] / ((df['Height'] / 100) ** 2)

    cluster_features = ['Height', 'Weight', 'BMI']
    X_cluster = df[cluster_features]
    
    print("\n--- Training KMeans Clustering Pipeline ---")
    cluster_pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('kmeans', KMeans(n_clusters=3, random_state=42, n_init=10))
    ])
    
    cluster_pipeline.fit(X_cluster)
    print("KMeans clustering pipeline trained successfully.")
    
    os.makedirs(models_dir, exist_ok=True)
    pkl_path = os.path.join(models_dir, 'cluster.pkl')
    joblib.dump({
        'pipeline': cluster_pipeline,
        'features': cluster_features
    }, pkl_path)
    print(f"Cluster pipeline saved to {pkl_path}")

if __name__ == "__main__":
    main()
