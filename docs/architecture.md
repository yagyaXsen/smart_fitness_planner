# Backend Architecture

The Smart Fitness Planner uses a modular, scalable, service-oriented architecture using **FastAPI**.

## Directory Layout

```text
backend/
├── app/
│   ├── main.py              # Entrypoint. Binds middleware and routers.
│   ├── routes.py            # API Controllers (e.g. /predict endpoint).
│   ├── schemas.py           # Pydantic validation models for I/O.
│   ├── services/            # Core business logic.
│   │   ├── predictor.py     # ML inference logic.
│   │   ├── recommender.py   # Rule-based diet/workout generation.
│   │   └── clustering.py    # Interpretation of unsupervised outputs.
│   ├── ml/                  # Machine Learning lifecycle.
│   │   ├── train.py         # Regression model training loop.
│   │   ├── cluster.py       # Unsupervised model training loop.
│   │   ├── preprocess.py    # Shared feature engineering functions.
│   │   └── evaluate.py      # Metric calculation and plotting.
├── models/                  # Serialized .pkl Scikit-Learn objects.
└── data/                    # (Root) Shared CSV datasets.
```

## Request Flow
1. **Client** hits `/predict` with JSON payload.
2. **`routes.py`** validates against `schemas.UserInput`.
3. **`services/predictor.py`** runs feature engineering (from `ml/preprocess.py`) and passes scaled features through the `model.pkl` Random Forest pipeline.
4. **`services/recommender.py`** and **`clustering.py`** generate rule-based dynamic strings and schedules.
5. Data is structured back into `schemas.PredictionResponse` and returned to the client.
