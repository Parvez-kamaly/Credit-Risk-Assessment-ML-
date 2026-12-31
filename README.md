# Credit Risk Assessment System

An end-to-end Machine Learning application for predicting loan default risk using XGBoost, FastAPI, and Streamlit.

The system estimates the probability of a loan applicant defaulting and classifies the applicant into **Default** or **Non-Default** based on an optimized decision threshold.

## Project Overview

Credit risk assessment is an important process in financial institutions. Identifying applicants who may default on their loans helps financial institutions better understand potential lending risks.

This project implements a Machine Learning-based Credit Risk Assessment System that:

- Predicts the probability of loan default.
- Classifies applicants as Default or Non-Default.
- Uses a calibrated XGBoost classification model.
- Applies a decision threshold for classification.
- Provides a REST API using FastAPI.
- Provides an interactive web interface using Streamlit.

**Note:** This system provides risk predictions only. It does not make actual loan approval or rejection decisions.

## Key Features

- XGBoost-based binary classification.
- Data preprocessing integrated into the ML pipeline.
- Probability calibration.
- Optimized classification threshold.
- Input validation using Pydantic.
- REST API development with FastAPI.
- Interactive frontend with Streamlit.
- API integration using Python Requests.
- Prediction probability and risk classification display.

## Machine Learning Workflow

The project follows an end-to-end Machine Learning workflow:

1. Data Collection and Understanding
2. Exploratory Data Analysis (EDA)
3. Data Cleaning and Preprocessing
4. Feature Analysis
5. Model Training
6. Model Evaluation
7. Hyperparameter Tuning
8. Probability Calibration
9. Threshold Optimization
10. Model Serialization using Joblib
11. Model Deployment using FastAPI and Streamlit

## Model Information

**Algorithm:** XGBoost Classifier

**Problem Type:** Binary Classification

**Target Variable:** `loan_status`

| Target | Meaning |
|---|---|
| 0 | Non-Default |
| 1 | Default |

The trained model uses a preprocessing pipeline that handles numerical and categorical features.

### Input Features

**Numerical Features**
- `person_age`
- `person_income`
- `person_emp_length`
- `loan_amnt`
- `loan_int_rate`
- `loan_percent_income`
- `cb_person_cred_hist_length`

**Categorical Features**
- `person_home_ownership`
- `loan_intent`
- `loan_grade`
- `cb_person_default_on_file`

### Model Prediction

The model returns:

- Default probability.
- Predicted class (0 or 1).

The classification is determined using the saved optimized decision threshold.

## Project Architecture

```text
Credit_card_FastAPI/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── model_service.py
│   └── schemas.py
│
├── frontend/
│   ├── __init__.py
│   └── frontend.py
│
├── models/
│   ├── credit_risk_model.pkl
│   └── best_threshold.pkl
│
├── notebooks/
│   └── Credit_card_Assesment_using_SHAP_(1).ipynb
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Model Interpretation | SHAP |
| Model Serialization | Joblib |
| Backend | FastAPI |
| API Server | Uvicorn |
| Frontend | Streamlit |
| API Communication | Requests |
| Notebook Environment | Jupyter Notebook, Google Colab |
| Version Control | Git, GitHub |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Parvez-kamaly/Credit-Risk-Assessment-ML-.git
```

### 2. Navigate to the Project Directory

```bash
cd Credit-Risk-Assessment-ML-
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

The project consists of two components: FastAPI backend and Streamlit frontend.

### 1. Start FastAPI Backend

From the project root:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

Health check endpoint:

`http://127.0.0.1:8000/health`

### 2. Start Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/frontend.py
```

The Streamlit application will be available at:

`http://localhost:8501`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/predict` | Predict loan default risk |

### Prediction Response Example

```json
{
  "probability": 0.9519,
  "prediction": 1
}
```

Interpretation:

- `probability`: Estimated default probability.
- `prediction = 0`: Non-Default.
- `prediction = 1`: Default.

The example above is illustrative.

## Model Artifacts

The trained model and optimized threshold are stored in the `models/` directory.

- `credit_risk_model.pkl` — Calibrated XGBoost model pipeline.
- `best_threshold.pkl` — Saved classification threshold.

These artifacts are loaded by the backend during application startup.

## Future Improvements

- Docker containerization.
- CI/CD automation using GitHub Actions.
- Deployment to a cloud platform.
- MLflow experiment tracking.
- Model monitoring and performance tracking.
- Automated model retraining pipeline.

## Author

**Parvez Kamaly**

Electrical and Electronic Engineering Graduate | Aspiring Machine Learning Engineer

GitHub: [Parvez-kamaly](https://github.com/Parvez-kamaly)

---

*This project was developed as an end-to-end Machine Learning portfolio project, covering model development, API integration, and interactive application development.*

GitHub: [Parvez-kamaly](https://github.com/Parvez-kamaly)

---

*This project was developed as an end-to-end Machine Learning portfolio project, covering model development, API integration, and interactive application development.*
