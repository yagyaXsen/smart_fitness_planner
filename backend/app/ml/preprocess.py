def extract_goal(disease_str):
    """Encodes goal into numeric format (-1 for loss, 0 for maintain, 1 for gain)."""
    d = str(disease_str).lower()
    if 'loss' in d: return -1
    if 'gain' in d: return 1
    return 0

def map_activity_level(level_str):
    """Maps human-readable activity level to a BMR multiplier."""
    l = str(level_str).lower()
    if 'extra' in l or 'extremely' in l: return 1.9
    if 'very' in l: return 1.725
    if 'moderately' in l: return 1.55
    if 'lightly' in l: return 1.375
    return 1.2 # Sedentary default

def calculate_bmr(weight, height, age, gender_num):
    """Calculates Basal Metabolic Rate using the Mifflin-St Jeor Equation."""
    base = (10 * weight) + (6.25 * height) - (5 * age)
    if gender_num == 0: # Male
        return base + 5
    else: # Female
        return base - 161
