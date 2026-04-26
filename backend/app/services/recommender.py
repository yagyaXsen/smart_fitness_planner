import random

WORKOUTS = {
    "Push": [
        {
            "variation_name": "Strength Focus",
            "type": "strength",
            "exercises": [
                {"name": "Barbell Bench Press", "sets": "4", "reps": "4-6"},
                {"name": "Overhead Press", "sets": "4", "reps": "4-6"},
                {"name": "Incline Dumbbell Press", "sets": "3", "reps": "8-10"},
                {"name": "Tricep Dips", "sets": "3", "reps": "8-10"}
            ]
        },
        {
            "variation_name": "Hypertrophy Focus",
            "type": "hypertrophy",
            "exercises": [
                {"name": "Dumbbell Bench Press", "sets": "4", "reps": "8-12"},
                {"name": "Seated Dumbbell Press", "sets": "3", "reps": "8-12"},
                {"name": "Cable Crossovers", "sets": "3", "reps": "12-15"},
                {"name": "Overhead Tricep Extension", "sets": "3", "reps": "10-15"},
                {"name": "Lateral Raises", "sets": "4", "reps": "15-20"}
            ]
        },
        {
            "variation_name": "Beginner / Machine Focus",
            "type": "beginner",
            "exercises": [
                {"name": "Machine Chest Press", "sets": "3", "reps": "10-12"},
                {"name": "Machine Shoulder Press", "sets": "3", "reps": "10-12"},
                {"name": "Pec Deck Flyes", "sets": "3", "reps": "12-15"},
                {"name": "Tricep Pushdowns", "sets": "3", "reps": "12-15"}
            ]
        }
    ],
    "Pull": [
        {
            "variation_name": "Strength Focus",
            "type": "strength",
            "exercises": [
                {"name": "Barbell Rows", "sets": "4", "reps": "4-6"},
                {"name": "Weighted Pull-ups", "sets": "4", "reps": "4-6"},
                {"name": "Barbell Shrugs", "sets": "3", "reps": "8-10"},
                {"name": "Barbell Bicep Curls", "sets": "3", "reps": "6-8"}
            ]
        },
        {
            "variation_name": "Hypertrophy Focus",
            "type": "hypertrophy",
            "exercises": [
                {"name": "Lat Pulldowns", "sets": "4", "reps": "8-12"},
                {"name": "Seated Cable Rows", "sets": "4", "reps": "8-12"},
                {"name": "Face Pulls", "sets": "3", "reps": "12-15"},
                {"name": "Incline Dumbbell Curls", "sets": "3", "reps": "10-12"},
                {"name": "Hammer Curls", "sets": "3", "reps": "10-12"}
            ]
        },
        {
            "variation_name": "Beginner / Machine Focus",
            "type": "beginner",
            "exercises": [
                {"name": "Machine Row", "sets": "3", "reps": "10-12"},
                {"name": "Assisted Pull-ups", "sets": "3", "reps": "8-10"},
                {"name": "Dumbbell Shrugs", "sets": "3", "reps": "12-15"},
                {"name": "Cable Bicep Curls", "sets": "3", "reps": "12-15"}
            ]
        }
    ],
    "Legs": [
        {
            "variation_name": "Strength Focus",
            "type": "strength",
            "exercises": [
                {"name": "Barbell Squats", "sets": "4", "reps": "4-6"},
                {"name": "Romanian Deadlifts", "sets": "4", "reps": "6-8"},
                {"name": "Leg Press", "sets": "3", "reps": "8-10"},
                {"name": "Standing Calf Raises", "sets": "4", "reps": "8-10"}
            ]
        },
        {
            "variation_name": "Hypertrophy Focus",
            "type": "hypertrophy",
            "exercises": [
                {"name": "Hack Squat", "sets": "4", "reps": "8-12"},
                {"name": "Leg Extensions", "sets": "3", "reps": "12-15"},
                {"name": "Lying Leg Curls", "sets": "3", "reps": "10-12"},
                {"name": "Walking Lunges", "sets": "3", "reps": "12-15 steps"},
                {"name": "Seated Calf Raises", "sets": "4", "reps": "15-20"}
            ]
        },
        {
            "variation_name": "Beginner / Machine Focus",
            "type": "beginner",
            "exercises": [
                {"name": "Goblet Squats", "sets": "3", "reps": "10-12"},
                {"name": "Leg Press", "sets": "3", "reps": "10-12"},
                {"name": "Seated Leg Curls", "sets": "3", "reps": "12-15"},
                {"name": "Calf Raises on Leg Press", "sets": "3", "reps": "12-15"}
            ]
        }
    ],
    "Cardio_Core": [
         {
            "variation_name": "HIIT & Core",
            "type": "fat_loss",
            "exercises": [
                {"name": "Treadmill Sprints", "sets": "8", "reps": "30s on, 30s off"},
                {"name": "Plank", "sets": "3", "reps": "60s"},
                {"name": "Russian Twists", "sets": "3", "reps": "20 reps"},
                {"name": "Leg Raises", "sets": "3", "reps": "15 reps"}
            ]
        },
        {
            "variation_name": "LISS & Core",
            "type": "fat_loss",
            "exercises": [
                {"name": "Incline Walk / Cycling", "sets": "1", "reps": "30-45 mins"},
                {"name": "Ab Crunch Machine", "sets": "3", "reps": "15-20"},
                {"name": "Bicycle Crunches", "sets": "3", "reps": "20 reps"}
            ]
        }
    ],
    "Chest_Triceps": [
        {
            "variation_name": "Chest & Triceps Focus",
            "type": "hypertrophy",
            "exercises": [
                {"name": "Barbell Bench Press", "sets": "4", "reps": "8-10"},
                {"name": "Incline Dumbbell Press", "sets": "3", "reps": "10-12"},
                {"name": "Cable Crossovers", "sets": "3", "reps": "12-15"},
                {"name": "Tricep Pushdowns", "sets": "4", "reps": "10-15"},
                {"name": "Overhead Tricep Extension", "sets": "3", "reps": "12-15"}
            ]
        }
    ],
    "Back_Biceps": [
        {
            "variation_name": "Back & Biceps Focus",
            "type": "hypertrophy",
            "exercises": [
                {"name": "Lat Pulldowns", "sets": "4", "reps": "8-12"},
                {"name": "Barbell Rows", "sets": "4", "reps": "8-10"},
                {"name": "Face Pulls", "sets": "3", "reps": "12-15"},
                {"name": "Barbell Bicep Curls", "sets": "4", "reps": "10-12"},
                {"name": "Hammer Curls", "sets": "3", "reps": "10-15"}
            ]
        }
    ],
    "Legs_Shoulders": [
        {
            "variation_name": "Legs & Shoulders Focus",
            "type": "hypertrophy",
            "exercises": [
                {"name": "Barbell Squats", "sets": "4", "reps": "8-10"},
                {"name": "Leg Press", "sets": "3", "reps": "10-12"},
                {"name": "Overhead Press", "sets": "4", "reps": "8-10"},
                {"name": "Lateral Raises", "sets": "4", "reps": "15-20"},
                {"name": "Standing Calf Raises", "sets": "4", "reps": "15-20"}
            ]
        }
    ]
}

MEALS = {
    "Breakfast": [
        {"name": "Oatmeal with Peanut Butter and Banana", "tags": ["high-carb", "high-calorie", "veg"]},
        {"name": "Egg White Scramble with Spinach and Toast", "tags": ["high-protein", "low-calorie", "non-veg"]},
        {"name": "Greek Yogurt with Berries and Honey", "tags": ["high-protein", "low-calorie", "veg"]},
        {"name": "Protein Pancakes with Maple Syrup", "tags": ["high-protein", "high-calorie", "veg"]},
        {"name": "Avocado Toast with Poached Eggs", "tags": ["balanced", "veg"]}
    ],
    "Lunch": [
        {"name": "Grilled Chicken Breast with Quinoa and Broccoli", "tags": ["high-protein", "balanced", "non-veg"]},
        {"name": "Large Mixed Salad with Grilled Tofu and Balsamic", "tags": ["low-calorie", "high-protein", "veg"]},
        {"name": "Beef Rice Bowl with Black Beans and Corn", "tags": ["high-calorie", "high-carb", "high-protein", "non-veg"]},
        {"name": "Lentil Soup with Whole Wheat Pita", "tags": ["balanced", "high-carb", "veg"]},
        {"name": "Tuna Salad Lettuce Wraps", "tags": ["low-calorie", "high-protein", "non-veg"]}
    ],
    "Dinner": [
        {"name": "Baked Salmon with Sweet Potato and Asparagus", "tags": ["high-protein", "balanced", "non-veg"]},
        {"name": "Turkey Chili with Brown Rice", "tags": ["high-protein", "high-carb", "non-veg"]},
        {"name": "Zucchini Noodles with Tofu and Pesto", "tags": ["low-calorie", "veg"]},
        {"name": "Chicken Stir-fry with Soba Noodles", "tags": ["high-protein", "high-calorie", "non-veg"]},
        {"name": "Cauliflower Rice with Grilled Shrimp", "tags": ["low-calorie", "high-protein", "non-veg"]}
    ],
    "Snack": [
        {"name": "Handful of Mixed Nuts and an Apple", "tags": ["balanced", "veg"]},
        {"name": "Protein Shake with Whole Milk", "tags": ["high-protein", "high-calorie", "veg"]},
        {"name": "Cottage Cheese with Pineapple", "tags": ["high-protein", "low-calorie", "veg"]},
        {"name": "Rice Cakes with Almond Butter", "tags": ["high-carb", "veg"]},
        {"name": "Hard Boiled Eggs", "tags": ["high-protein", "low-calorie", "non-veg"]}
    ]
}

def get_dynamic_workout_plan(goal, activity_level="moderately active"):
    goal = str(goal).lower()
    activity = str(activity_level).lower()
    
    plan = []
    days = ["Day 1: Push", "Day 2: Pull", "Day 3: Rest", "Day 4: Legs", "Day 5: Upper Body", "Day 6: Lower Body / Cardio", "Day 7: Rest"]
    
    # Select specific variations based on goal
    def pick_variation(workout_category, goal):
        variations = WORKOUTS.get(workout_category, [])
        if not variations: return None
        
        valid_variations = variations
        
        # Filter by goal first
        if goal == 'gain':
            valid_variations = [v for v in variations if v['type'] in ['strength', 'hypertrophy']]
        elif goal == 'loss':
            valid_variations = [v for v in variations if v['type'] in ['hypertrophy', 'beginner', 'fat_loss']]
            
        # Further filter by activity level
        if 'sedentary' in activity or 'lightly' in activity:
            # Prefer beginner if they are mostly inactive
            beginner_vars = [v for v in valid_variations if v['type'] == 'beginner']
            if beginner_vars:
                valid_variations = beginner_vars
                
        if not valid_variations:
            valid_variations = variations
            
        return random.choice(valid_variations)

    # Determine split frequency based on activity level
    possible_splits = ["5-day"]
    if 'sedentary' in activity or 'lightly' in activity:
        possible_splits = ["3-day", "5-day"] # Let's provide a 3-day and a 5-day beginner option
    elif 'very' in activity or 'extra' in activity or 'extremely' in activity:
        possible_splits = ["5-day", "6-day"]
    else:
        possible_splits = ["5-day", "6-day"]
        
    generated_plans = []
    
    if "3-day" in possible_splits:
        push = pick_variation("Push", goal)
        pull = pick_variation("Pull", goal)
        legs = pick_variation("Legs", goal)
        generated_plans.append({
            "split_name": "3-Day Split (Beginner / Light)",
            "days": [
                {"day": "Day 1: Full Body / Push", "workout": push},
                {"day": "Day 2: Rest", "workout": None},
                {"day": "Day 3: Full Body / Pull", "workout": pull},
                {"day": "Day 4: Rest", "workout": None},
                {"day": "Day 5: Full Body / Legs", "workout": legs},
                {"day": "Day 6: Rest / Light Activity", "workout": None},
                {"day": "Day 7: Rest", "workout": None}
            ]
        })
        
    if "5-day" in possible_splits:
        push = pick_variation("Push", goal)
        pull = pick_variation("Pull", goal)
        legs = pick_variation("Legs", goal)
        if goal == 'loss':
            cardio = pick_variation("Cardio_Core", goal)
            generated_plans.append({
                "split_name": "5-Day Split (Fat Loss Focus)",
                "days": [
                    {"day": "Day 1: Push", "workout": push},
                    {"day": "Day 2: Pull", "workout": pull},
                    {"day": "Day 3: Rest", "workout": None},
                    {"day": "Day 4: Legs", "workout": legs},
                    {"day": "Day 5: Active Recovery / Cardio", "workout": cardio},
                    {"day": "Day 6: Full Body Circuit (Light)", "workout": pick_variation("Push", "loss")},
                    {"day": "Day 7: Rest", "workout": None}
                ]
            })
        else:
            generated_plans.append({
                "split_name": "5-Day Split (Hypertrophy / Strength)",
                "days": [
                    {"day": "Day 1: Push", "workout": push},
                    {"day": "Day 2: Pull", "workout": pull},
                    {"day": "Day 3: Rest", "workout": None},
                    {"day": "Day 4: Legs", "workout": legs},
                    {"day": "Day 5: Upper Body", "workout": pick_variation("Push", goal)},
                    {"day": "Day 6: Lower Body", "workout": pick_variation("Legs", goal)},
                    {"day": "Day 7: Rest", "workout": None}
                ]
            })

    if "6-day" in possible_splits:
        ct = pick_variation("Chest_Triceps", goal)
        bb = pick_variation("Back_Biceps", goal)
        ls = pick_variation("Legs_Shoulders", goal)
        generated_plans.append({
            "split_name": "6-Day Split (Intense / Focused)",
            "days": [
                {"day": "Day 1: Chest & Triceps", "workout": ct},
                {"day": "Day 2: Back & Biceps", "workout": bb},
                {"day": "Day 3: Legs & Shoulders", "workout": ls},
                {"day": "Day 4: Chest & Triceps", "workout": ct},
                {"day": "Day 5: Back & Biceps", "workout": bb},
                {"day": "Day 6: Legs & Shoulders", "workout": ls},
                {"day": "Day 7: Rest", "workout": None}
            ]
        })
    
    return generated_plans

def get_dynamic_meal_plan(goal, dietary_preference="non-vegetarian"):
    goal = str(goal).lower()
    pref = str(dietary_preference).lower()
    
    dynamic_meals = {}
    
    for meal_type, options in MEALS.items():
        # First filter by dietary preference
        if pref == "vegetarian":
            valid_options = [m for m in options if 'veg' in m['tags']]
        else:
            valid_options = options # Non-veg can eat both
            
        # Then filter by goal
        if goal == 'gain':
            goal_options = [m for m in valid_options if 'high-calorie' in m['tags'] or 'high-carb' in m['tags']]
        elif goal == 'loss':
            goal_options = [m for m in valid_options if 'low-calorie' in m['tags'] or ('high-protein' in m['tags'] and 'high-calorie' not in m['tags'])]
        else:
            goal_options = valid_options
            
        if len(goal_options) < 1:
            goal_options = valid_options # Fallback if goal specific doesn't exist
            
        # Select 2 random options
        selected = random.sample(goal_options, min(2, len(goal_options)))
        dynamic_meals[meal_type] = selected
        
    return dynamic_meals
