import joblib
from pathlib import Path

# define model file paths 
BASE_DIR = Path(__file__).resolve().parent.parent  # location of model_service.py file 

MODEL_PATH = BASE_DIR / "models" / "credit_risk_model.pkl"
THRESHOLD_PATH = BASE_DIR / "models" / "best_threshold.pkl"

#load calibrated model 
model = joblib.load(MODEL_PATH)  

# load threshold model 
threshold = joblib.load(THRESHOLD_PATH)