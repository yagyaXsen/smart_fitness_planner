def interpret_cluster(bmi: float) -> str:
    """
    Returns a human-readable cluster segment based on the model's logic.
    For simplicity and robustness, maps directly via BMI thresholds which align with the KMeans centroids.
    """
    if bmi < 18.5:
        return "Lean / Underweight Segment"
    elif bmi < 25:
        return "Normal Weight Segment"
    else:
        return "Overweight / High BMI Segment"

def get_progress_estimate(goal: str, pred_weight_change: float) -> str:
    """
    Formats the progress range based on the predicted weight change and goal.
    """
    if goal.lower() == 'maintain':
        return "Weight maintained, slow body recomposition"
    
    low_prog = abs(pred_weight_change) * 0.8
    high_prog = abs(pred_weight_change) * 1.2
    action = "gained" if pred_weight_change > 0 else "lost"
    
    if goal.lower() == 'loss' and action == 'gained': 
        action = 'lost' # Force text alignment
        
    return f"{low_prog:.1f} - {high_prog:.1f} kg {action} per week"
