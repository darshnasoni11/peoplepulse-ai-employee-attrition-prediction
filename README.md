<div align="center">

# PeoplePulse AI
### Employee Attrition Prediction | End-to-End Machine Learning Application

**Turn employee data into an estimated attrition-risk signal with an interactive ML-powered web application.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20App-6C4CE3?style=for-the-badge)](https://peoplepulse-ai-navy.vercel.app/)
[![API Docs](https://img.shields.io/badge/API-Swagger%20Docs-159D82?style=for-the-badge)](https://peoplepulse-ai-api.onrender.com/docs)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-Vite-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

</div>

---

## 🚀 Live Project

- **Application:** https://peoplepulse-ai-navy.vercel.app/
- **Backend API:** https://peoplepulse-ai-api.onrender.com
- **Interactive API documentation:** https://peoplepulse-ai-api.onrender.com/docs
- **Developer portfolio:** https://techdarshna.netlify.app/

## 📌 Overview

PeoplePulse AI is an end-to-end machine learning project that estimates whether an employee is likely to stay or leave, based on employee-related input features. It demonstrates a complete applied ML workflow: data preparation, exploratory analysis, model comparison, hyperparameter tuning, model evaluation, API development, frontend integration, and cloud deployment.

The deployed API uses a tuned **Logistic Regression** model. The project also compares Decision Tree and Random Forest models so that performance is assessed using more than accuracy alone.

## ✨ Key Features

- Interactive employee-input form and prediction result.
- Estimated attrition probability returned by the model.
- Data preprocessing and exploratory data analysis.
- Comparison of Logistic Regression, Decision Tree, and Random Forest.
- Hyperparameter tuning and held-out test evaluation.
- FastAPI REST API with Swagger documentation.
- React + Vite frontend with animated interface.
- Separate frontend and backend cloud deployments.

## 🧰 Technology Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Machine learning | Scikit-learn |
| API | FastAPI, Uvicorn |
| Frontend | React, Vite, JavaScript |
| UI / animation | CSS, Motion, Lucide React |
| Model persistence | Joblib |
| Deployment | Vercel (frontend), Render (backend) |
| Version control | Git, GitHub |

## 🧪 Machine Learning Workflow

1. **Dataset:** IBM HR Analytics Employee Attrition dataset (1,470 records and 35 original columns).
2. **Data preparation:** Removed identifier and constant columns; encoded the target as `No = 0`, `Yes = 1`.
3. **Feature preparation:** Final modeling table contained 30 input features (23 numerical and 7 categorical).
4. **Data splitting:** Stratified 80:20 train/test split with `random_state=42`.
5. **Model experiments:** Logistic Regression, Decision Tree, and Random Forest.
6. **Tuning:** Cross-validation and hyperparameter search for the candidate models.
7. **Evaluation:** Accuracy, attrition-class precision, recall, F1-score, and ROC-AUC.
8. **Serving:** The selected tuned Logistic Regression model is loaded by FastAPI and called by the React frontend.

## 📊 Tuned Model Results

Held-out test-set results:

| Model | Accuracy | Precision* | Recall* | F1-score* | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 76.87% | 0.3820 | 0.7234 | 0.5000 | 0.7985 |
| Decision Tree | 69.05% | 0.2317 | 0.4043 | 0.2946 | 0.6592 |
| Random Forest | 78.57% | 0.3947 | 0.6383 | 0.4878 | 0.7874 |

\*Precision, recall, and F1-score refer to the positive **Attrition = Yes** class.

**API model:** Tuned Logistic Regression. It offers the strongest attrition-class recall and F1-score among these tuned test results, while Random Forest has the highest accuracy. This is a deliberate metric trade-off, not a claim that one model is best on every metric.

## 🏗️ Application Architecture

```text
User
  │
  ▼
React + Vite Frontend (Vercel)
  │  HTTPS request
  ▼
FastAPI REST API (Render)
  │
  ▼
Preprocessing + Tuned Logistic Regression
  │
  ▼
Prediction + Attrition Probability
  │
  ▼
Result displayed in the web application
```

![PeoplePulse AI architecture](assets/architecture.png)

## 📁 Repository Structure

```text
peoplepulse-ai/
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── models/
│   │   └── attrition_model.pkl
│   ├── notebooks/
│   │   ├── 01_eda.py
│   │   ├── 02_*.py
│   │   ├── 03_*.py
│   │   ├── 04_*.py
│   │   └── 05_model_evaluation.py
│   ├── requirements.txt
│   └── .python-version
├── src/
│   ├── App.jsx
│   ├── PredictionStudio.jsx
│   └── ContactSection.jsx
├── public/
├── package.json
├── vite.config.js
└── README.md
```

The original dataset and local processed-data artifacts are excluded from version control. The trained model artifact required by the deployed API is included in the repository.

## 💻 Run Locally

### Prerequisites

- Python 3.13 (the deployment runtime is configured for Python 3.13.14)
- Node.js and npm

### 1. Clone the repository

```bash
git clone https://github.com/darshnasoni11/peoplepulse-ai-employee-attrition-prediction.git
cd peoplepulse-ai-employee-attrition-prediction
```

### 2. Install and start the backend

From the repository root:

```powershell
python -m venv backend/.venv
backend/.venv/Scripts/Activate.ps1
pip install -r backend/requirements.txt
python -m uvicorn app.main:app --app-dir backend --reload --host 127.0.0.1 --port 8000
```

Backend: http://127.0.0.1:8000  
Swagger docs: http://127.0.0.1:8000/docs

### 3. Configure and start the frontend

Open a second terminal at the repository root. Create a local `.env` file using `.env.example` as a reference, then run:

```bash
npm install
npm run dev
```

Frontend: http://localhost:5173

For local development, set `VITE_API_BASE_URL=http://127.0.0.1:8000`. The deployed Vercel project uses the Render API URL as its build-time environment value.

## 🔐 Environment Variables

| Variable | Where | Purpose |
|---|---|---|
| `VITE_API_BASE_URL` | Frontend | Base URL of the FastAPI service |
| `FRONTEND_ORIGINS` | Backend | Comma-separated allowed frontend origins for CORS |
| `PYTHON_VERSION` | Render | Python runtime version |

Never commit real secrets, credentials, or private environment files. `VITE_` variables are exposed to the browser bundle; only put public configuration values in them.

## 📈 Model Evaluation Visual

![Tuned model comparison](assets/model_comparison.png)

## 🔭 Potential Next Steps

- Add model explainability (for example, SHAP).
- Add clearer feature-level explanations for individual predictions.
- Evaluate calibration and decision thresholds.
- Add automated tests and deployment checks.
- Monitor model behavior and data drift.

## 👩‍💻 About the Developer

**Darshana Sonar**  
B.Tech — Artificial Intelligence and Data Science

- **LinkedIn:** [https://www.linkedin.com/in/darshna-sonar-20b594340](https://www.linkedin.com/in/darshna-sonar-20b594340)
- **Portfolio:** [https://techdarshna.netlify.app/](https://techdarshna.netlify.app/)
- **Email:** darshnasonar7@gmail.com

## ⚠️ Responsible Use

PeoplePulse AI is an educational portfolio project. Its predictions are statistical estimates based on the dataset and trained model. They may be affected by dataset limitations, sampling, and model error. **Do not use this application to make actual hiring, firing, promotion, or other employment decisions.** Any real-world use would require rigorous validation, fairness assessment, legal review, and human oversight.

---

<div align="center">

**Built as an end-to-end applied Machine Learning portfolio project.**

If you find this project useful, consider giving the repository a ⭐.

</div>
