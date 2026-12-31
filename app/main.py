from fastapi import FastAPI , HTTPException
from app.schemas import CreditRiskInput , CreditRiskResponse
from app.model_service import model, threshold
import pandas as pd

app = FastAPI (
    title="Credit Risk Assessment API",
    description="Machine Learning API for Credit Risk Prediction",
    version="1.0.0"
)

@app.get('/health') 
def health_check():
    return {
        'Status':'healthy',
        'Message':'Credit Risk Assessment API is running!'
        }
@app.post('/predict',response_model=CreditRiskResponse)
def predict(data : CreditRiskInput):
    try:
        #Input Data to Pandas DataFrame
        input_df = pd.DataFrame([data.model_dump()])

        #Model prediction 
        probability  = model.predict_proba(input_df)[0][1]

        #Apply Decision Threshold
        prediction = int(probability  >= threshold)

        return {
            "probability": float(probability),
            "prediction": prediction
        }
        
    except Exception:  
           raise HTTPException(
               status_code=500,
               detail="Internal server error during prediction."
        )