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
    goal = goal.lower()
    abs_change = abs(pred_weight_change)
    
    # If maintaining or change is negligible
    if 'maintain' in goal or abs_change < 0.05:
        return "Maintenance: Focus on body recomposition and consistency"
    
    # Ensure a visible range even for small changes
    low_prog = max(0.1, abs_change * 0.8)
    high_prog = max(0.2, abs_change * 1.2)
    
    # Determine direction based on goal to ensure professional phrasing
    action = "gained" if 'gain' in goal else "lost"
    
    return f"{low_prog:.2f} - {high_prog:.2f} kg {action} per week"
