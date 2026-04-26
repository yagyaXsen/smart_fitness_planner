import os
import json
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score, mean_absolute_error

def evaluate_models(models_dict, X_test, y_test):
    """
    Evaluates a dictionary of trained models and returns their metrics.
    """
    metrics = {}
    best_r2 = -float('inf')
    best_model_name = ""
    best_pipeline = None
    y_pred_best = None
    
    for name, pipeline in models_dict.items():
        y_pred = pipeline.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        
        metrics[name] = {"r2_score": r2, "mae": mae}
        
        if r2 > best_r2:
            best_r2 = r2
            best_model_name = name
            best_pipeline = pipeline
            y_pred_best = y_pred
            
    return metrics, best_model_name, best_pipeline, y_pred_best

def save_metrics_and_plot(metrics, y_test_cals, y_pred_cals, model_name, results_dir):
    """
    Saves metrics to JSON and plots Actual vs Predicted to PNG.
    """
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(os.path.join(results_dir, 'plots'), exist_ok=True)
    
    # Save Metrics
    metrics_path = os.path.join(results_dir, 'metrics.json')
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=4)
        
    # Generate Plot
    plot_path = os.path.join(results_dir, 'plots', 'actual_vs_predicted.png')
    plt.figure(figsize=(8, 6))
    plt.scatter(y_test_cals, y_pred_cals, alpha=0.6, color='blue', edgecolors='k')
    plt.plot([y_test_cals.min(), y_test_cals.max()], [y_test_cals.min(), y_test_cals.max()], 'r--', lw=2)
    plt.title(f'Actual vs Predicted Calories\n({model_name})')
    plt.xlabel('Actual Calories')
    plt.ylabel('Predicted Calories')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig(plot_path)
