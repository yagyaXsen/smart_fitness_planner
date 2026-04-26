# Smart Fitness Planner (ML-Based)

Smart Fitness Planner is an end-to-end machine learning-powered web application that provides personalized fitness and nutrition recommendations.

By analyzing user attributes such as height, weight, age, gender, activity level, and fitness goals, the system predicts macronutrient requirements and generates custom workout routines and meal plans.

---

## Project Overview

This project demonstrates the application of machine learning in personalized health and fitness planning.

The system:

* Predicts daily calorie and macronutrient requirements
* Generates adaptive workout plans
* Provides dynamic meal recommendations
* Combines machine learning models with rule-based logic for personalization

---

## Machine Learning Pipeline

```text
User Input → Feature Engineering → ML Model → Prediction → Recommendation
```

### Input Features

* Age
* Gender
* Height (cm)
* Weight (kg)
* Activity Level
* Goal (Fat Loss / Maintain / Muscle Gain)

---

### Feature Engineering

* BMI (Body Mass Index) derived from height and weight
* BMR (Basal Metabolic Rate) using the Mifflin-St Jeor Equation
* Activity multiplier based on lifestyle
* Goal encoding (-1: loss, 0: maintain, 1: gain)

---

## Models Used

### Multi-Output Regression (Nutrition Prediction)

A multi-output regression approach is used to predict:

* Calories
* Protein (g)
* Carbohydrates (g)
* Fats (g)

Models:

* Linear Regression (baseline)
* Random Forest Regressor (selected model)

Random Forest was selected due to its ability to capture non-linear relationships between body metrics and nutritional requirements.

---

### KMeans Clustering (User Segmentation)

An unsupervised learning approach used to segment users based on:

* Height
* Weight
* BMI

Clusters:

* Lean
* Normal
* Overweight

This segmentation improves personalization and contextual recommendations.

---

## Model Evaluation

Models were evaluated using:

* R² Score (goodness of fit)
* Mean Absolute Error (MAE) (prediction error)

### Results (Multi-Output Average)

| Model                    | R² Score | MAE    |
| ------------------------ | -------- | ------ |
| Linear Regression        | 0.3228   | 114.01 |
| Random Forest (Selected) | 0.3307   | 108.58 |

Random Forest achieved better performance and was selected as the final model.

---

## Visualization

The project includes evaluation visualization:

* Actual vs Predicted Calories

This helps validate model performance and understand prediction behavior.

---

## Recommendation System

### Workout Planning

* Dynamic workout splits (3-day, 5-day, 6-day)
* Based on:

  * Goal
  * Activity level
  * Cluster classification

---

### Diet Planning

* Multiple meal options per category
* Rule-based personalization:

| Goal        | Strategy                  |
| ----------- | ------------------------- |
| Muscle Gain | High calorie, high carb   |
| Fat Loss    | Low calorie, high protein |
| Maintain    | Balanced diet             |

---

## Project Architecture

```text
smart_fitness_planner/
├── backend/
│   ├── app/
│   │   ├── main.py              # Entrypoint (FastAPI)
│   │   ├── routes.py            # API Controllers (/predict)
│   │   ├── schemas.py           # Pydantic validation models
│   │   ├── services/            # Core business logic
│   │   │   ├── predictor.py     # ML inference logic
│   │   │   ├── recommender.py   # Rule-based diet/workout generation
│   │   │   └── clustering.py    # Unsupervised interpretation
│   │   └── ml/                  # Machine Learning lifecycle
│   │       ├── train.py         # Model training loop
│   │       ├── cluster.py       # KMeans training loop
│   │       ├── preprocess.py    # Feature engineering logic
│   │       └── evaluate.py      # Metric calculation and plotting
│   └── models/                  # Serialized .pkl files
├── data/                        # CSV datasets
├── docs/                        # Architecture & ML Pipeline documentation
├── results/                     # Generated plots and metrics.json
└── frontend/                    # React UI application
```

---

## Dataset

* Synthetic dataset (500+ samples)
* Includes physical attributes, activity levels, and nutritional targets
* Designed to simulate realistic fitness scenarios

---

## Key Highlights

* Multi-output regression for macronutrient prediction
* Feature engineering (BMI, BMR, activity multiplier)
* Model comparison (Linear Regression vs Random Forest)
* KMeans clustering for user segmentation
* Hybrid system (machine learning + rule-based recommendations)
* End-to-end full-stack implementation

---

## Disclaimer

This project is for educational purposes only and does not replace professional medical or fitness advice.

---

## Author

Alok Kumar
