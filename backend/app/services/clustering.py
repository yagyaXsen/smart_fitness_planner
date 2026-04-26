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
        # Estimate a slow, natural body recomposition rate in grams
        return "50 - 150g muscle gain (recomposition)"
    
    # Ensure a visible range even for small changes
    low_prog = max(0.1, abs_change * 0.8)
    high_prog = max(0.2, abs_change * 1.2)
    
    # Determine direction based on goal
    action = "gained" if 'gain' in goal else "lost"
    
    # Use grams for values under 0.5kg for better UX
    if high_prog < 0.5:
        return f"{int(low_prog*1000)} - {int(high_prog*1000)}g {action} per week"
        
    return f"{low_prog:.2f} - {high_prog:.2f} kg {action} per week"

def get_muscle_gain_estimate(goal: str, pred_weight_change: float) -> str:
    """
    Estimates muscle gain specifically (usually 50-70% of total gain for natural trainees).
    """
    if 'gain' not in goal.lower() or pred_weight_change <= 0:
        return "N/A (Focus on maintenance/loss)"
        
    # Assume 60% of total gain is muscle if done optimally
    muscle_low = abs(pred_weight_change) * 0.4
    muscle_high = abs(pred_weight_change) * 0.7
    
    return f"{muscle_low:.2f} - {muscle_high:.2f} kg muscle mass per week"
