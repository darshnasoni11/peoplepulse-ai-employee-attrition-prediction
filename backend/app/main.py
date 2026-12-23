
import os
from pathlib import Path
from typing import Literal

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    PROJECT_ROOT
    / "backend"
    / "models"
    / "attrition_model.pkl"
)


# ==========================================
# 2. LOAD TRAINED ML MODEL
# ==========================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)

print("PeoplePulse AI Model Loaded Successfully!")


# ==========================================
# 3. CREATE FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="PeoplePulse AI API",
    description=(
        "Employee Attrition Prediction "
        "using Machine Learning."
    ),
    version="1.0.0"
)


# ==========================================
# 4. CORS CONFIGURATION
# ==========================================

frontend_origins = os.getenv("FRONTEND_ORIGINS", "")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

origins.extend(
    origin.strip().rstrip("/")
    for origin in frontend_origins.split(",")
    if origin.strip()
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


# ==========================================
# 5. EMPLOYEE INPUT SCHEMA
# ==========================================

class EmployeeFeatures(BaseModel):

    # Numerical Features

    Age: int
    DailyRate: int
    DistanceFromHome: int
    Education: int
    EnvironmentSatisfaction: int
    HourlyRate: int
    JobInvolvement: int
    JobLevel: int
    JobSatisfaction: int
    MonthlyIncome: int
    MonthlyRate: int
    NumCompaniesWorked: int
    PercentSalaryHike: int
    PerformanceRating: int
    RelationshipSatisfaction: int
    StockOptionLevel: int
    TotalWorkingYears: int
    TrainingTimesLastYear: int
    WorkLifeBalance: int
    YearsAtCompany: int
    YearsInCurrentRole: int
    YearsSinceLastPromotion: int
    YearsWithCurrManager: int

    # Categorical Features

    BusinessTravel: Literal[
        "Non-Travel",
        "Travel_Frequently",
        "Travel_Rarely"
    ]

    Department: Literal[
        "Human Resources",
        "Research & Development",
        "Sales"
    ]

    EducationField: Literal[
        "Human Resources",
        "Life Sciences",
        "Marketing",
        "Medical",
        "Other",
        "Technical Degree"
    ]

    Gender: Literal["Female", "Male"]

    JobRole: Literal[
        "Healthcare Representative",
        "Human Resources",
        "Laboratory Technician",
        "Manager",
        "Manufacturing Director",
        "Research Director",
        "Research Scientist",
        "Sales Executive",
        "Sales Representative"
    ]

    MaritalStatus: Literal[
        "Divorced",
        "Married",
        "Single"
    ]

    OverTime: Literal["No", "Yes"]


# ==========================================
# 6. HOME ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Welcome to PeoplePulse AI API!",
        "status": "Running",
        "model": "Logistic Regression"
    }


# ==========================================
# 7. HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": True
    }


# ==========================================
# 8. EMPLOYEE ATTRITION PREDICTION
# ==========================================

@app.post("/predict")
def predict_attrition(employee: EmployeeFeatures):

    try:

        # Convert input into DataFrame
        input_data = pd.DataFrame(
            [employee.model_dump()]
        )

        # Model prediction
        prediction = int(
            model.predict(input_data)[0]
        )

        # Probability of Attrition = Yes
        probability = float(
            model.predict_proba(input_data)[0][1]
        )

        # Interpret prediction
        result = (
            "Likely to Leave"
            if prediction == 1
            else "Likely to Stay"
        )

        return {
            "success": True,
            "prediction_code": prediction,
            "prediction": result,
            "attrition_probability": round(
                probability * 100, 2
            ),
            "threshold": 0.50,
            "model": "Logistic Regression",
            "disclaimer": (
                "Educational prediction only. "
                "Not suitable for employment decisions."
            )
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )
