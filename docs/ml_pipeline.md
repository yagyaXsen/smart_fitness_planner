# Machine Learning Pipeline

The Smart Fitness Planner employs a hybrid Machine Learning approach, combining supervised regression for precision targeting with unsupervised clustering for broad segmentation.

## 1. Feature Engineering (`preprocess.py`)
Raw inputs are mathematically transformed before inference to provide standard biological indicators:
* **BMI**: Calculated from Height and Weight.
* **BMR**: Calculated using the Mifflin-St Jeor equation.
* **Activity Multiplier**: A float applied to BMR to estimate Total Daily Energy Expenditure (TDEE).
* **Goal Encoding**: String intents are mapped to continuous/discrete arrays (-1, 0, 1).

## 2. Multi-Output Regression (`train.py`)
We use a **Random Forest Regressor** to predict 4 dependent variables (Calories, Protein, Carbs, Fat) from the engineered features.
* A `StandardScaler` normalizes the inputs.
* The model is evaluated against a `LinearRegression` baseline using R² and Mean Absolute Error (MAE).
* `matplotlib` is used to plot prediction drift and saves to `results/plots/actual_vs_predicted.png`.

## 3. User Segmentation (`cluster.py`)
An unsupervised **K-Means Clustering** model segments the user base into 3 distinct clusters based on Height, Weight, and BMI.
* Clusters align roughly with Lean, Normal, and Overweight archetypes.
* This allows the rule engine to apply contextual logic for workout selection and tone.

## 4. Model Persistence
All pipelines are exported as `.pkl` files into `backend/models/` using `joblib`, making them ultra-portable and decoupled from the active memory footprint of the API server.
