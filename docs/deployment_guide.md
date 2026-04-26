# 🚀 Deployment Guide: Backend on Render

Follow these steps to deploy your modular FastAPI backend to **Render**.

## 1. Prepare your GitHub Repository
Ensure you have pushed the latest refactored code to your GitHub repository. The structure should look like this:
```text
smart_fitness_planner/
├── backend/
│   ├── app/
│   ├── models/
│   ├── requirements.txt
│   └── ...
├── data/
└── ...
```

## 2. Create a New Web Service on Render
1. Log in to your [Render Dashboard](https://dashboard.render.com/).
2. Click **New +** and select **Web Service**.
3. Connect your GitHub repository.

## 3. Configure the Web Service
In the configuration screen, set the following values:

*   **Name**: `smart-fitness-backend` (or any name you prefer)
*   **Environment**: `Python 3`
*   **Region**: Select the one closest to you.
*   **Branch**: `main`
*   **Root Directory**: `backend`  <-- ⚠️ **IMPORTANT**: Set this to `backend`
*   **Build Command**: `pip install -r requirements.txt`
*   **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port 10000`

## 4. Environment Variables (Optional)
If you decide to change ports or URLs in the future, you can add them in the **Environment** tab. For now, the defaults should work.

## 5. Verify the Deployment
Once Render finished building and deploying:
1. Copy the **Service URL** provided by Render (e.g., `https://smart-fitness-backend.onrender.com`).
2. Open `frontend/src/App.jsx`.
3. Update the `fetch` URL in the `handleSubmit` function:
   ```javascript
   // Change this line:
   const response = await fetch('http://localhost:8000/predict', { ...
   
   // To this:
   const response = await fetch('https://smart-fitness-backend.onrender.com/predict', { ...
   ```
4. Push the frontend changes to GitHub.

## 💡 Troubleshooting
*   **Port Issues**: Render expects the app to listen on the port they provide. Using `--port 10000` is a safe default, or you can use `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
*   **Module Not Found**: Ensure the **Root Directory** is set to `backend`. This ensures that `app.main:app` correctly points to `backend/app/main.py`.
*   **Missing Models**: Ensure your `.pkl` files are committed to GitHub (or at least the ones needed for inference). Note: If your `.gitignore` has `*.pkl`, you might need to force add them: `git add -f backend/models/*.pkl`.
