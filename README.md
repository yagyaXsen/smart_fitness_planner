# Smart Fitness Planner 💪

Smart Fitness Planner is an end-to-end Machine Learning-driven web application designed to provide highly personalized fitness and nutrition recommendations. By analyzing a user's physical profile (height, weight, age, gender) along with their lifestyle (activity level) and goals, the system intelligently predicts macronutrient needs and generates a custom, dynamic workout and meal plan.

## 🧠 ML Pipeline

The project implements a robust Scikit-Learn pipeline to handle the end-to-end data processing and prediction:

1. **Input**: User physical attributes and goals are collected via a React frontend.
2. **Feature Engineering**: 
   - **BMI** (Body Mass Index) is calculated from height and weight.
   - **BMR** (Basal Metabolic Rate) is calculated using the Mifflin-St Jeor Equation.
   - **Activity Multiplier** is applied based on lifestyle.
   - **Goal Encoding** is performed to map string goals to numerical weights (-1 for loss, 1 for gain).
3. **Scaling**: Features are standardized using `StandardScaler`.
4. **Modeling**: The data is passed through multiple regression models to predict exact targets.
5. **Post-Processing**: Continuous outputs are converted into human-readable confidence ranges (±5-10%).
6. **Recommendation Engine**: A custom rule-based engine (`rule_engine.py`) takes the ML goal classification and activity level to build custom, daily workout splits (3-day, 5-day, or 6-day) and balanced meal options.

## 🤖 Models Used

### Multi-Output Regression (Nutrition Prediction)
We trained and compared multiple models to predict 4 distinct continuous variables simultaneously: Calories, Protein (g), Carbohydrates (g), and Fats (g).
- **Linear Regression**: Used as the baseline model.
- **Random Forest Regressor**: Selected as the final model due to its superior performance in handling the non-linear relationships between body metrics and nutritional targets.

### KMeans Clustering (User Segmentation)
We use an unsupervised **KMeans** clustering model to group users based on their Height, Weight, and BMI. The model identifies 3 distinct clusters (Lean, Normal, Overweight) which help tailor the tone of the UI and estimate progress.

## 📊 Evaluation Metrics

During the model evaluation phase on the synthetic dataset, the models achieved the following metrics (Multi-Output Averages):

* **Linear Regression**:
  * R² Score: `0.3228`
  * Mean Absolute Error (MAE): `114.0136`
* **Random Forest Regressor** (Selected):
  * R² Score: `0.3307`
  * Mean Absolute Error (MAE): `108.5890`

*Note: As this model is trained on a generalized synthetic nutritional dataset, the R² score reflects the high variance in human dietary habits rather than pure mathematical error. The Random Forest successfully minimizes the absolute error across all 4 macronutrient targets.*

## 📁 Dataset

The model is trained on a dataset containing varying physical profiles alongside their corresponding dietary requirements. The dataset is located in `data/dataset.csv`. Features include Gender, Age, Height, Weight, and Activity Level, with target labels for daily Calories, Protein, Carbohydrates, and Fat.

---

## 🏗️ Project Architecture

The project has been refactored into a highly modular, production-ready backend service:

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
*Built as a comprehensive ML portfolio project demonstrating feature engineering, scikit-learn pipelines, clustering, model comparison, and full-stack integration.*
