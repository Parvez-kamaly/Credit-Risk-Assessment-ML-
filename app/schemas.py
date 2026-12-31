from pydantic import BaseModel,Field
from typing import Literal,Annotated

# input validate by the API 
class  CreditRiskInput(BaseModel):
    
    # Numerical features 
    person_age : Annotated[int,Field(...,ge = 18 ,lt = 100 ,description = 'Age of the applicant')]
    person_income: Annotated[int,Field(...,gt = 4000 ,lt = 6000000,description ='Annual income')]
    person_emp_length:  Annotated[ float | None, Field(default=None, ge=0, description="Employment length in years")]
    loan_amnt: Annotated[float, Field(...,gt=0, description="Requested loan amount")]
    loan_int_rate:  Annotated[ float | None, Field(default=None, gt=0, description="Loan interest rate")]

    loan_percent_income: Annotated[float, Field(...,ge=0, le=1, description="Loan amount as a proportion of income")]
    cb_person_cred_hist_length: Annotated[int, Field(...,ge=0, description="Credit history length in years")]

    # categorical features 
    person_home_ownership: Literal[  "RENT", "OWN", "MORTGAGE", "OTHER"]
    loan_intent: Literal[
        "PERSONAL",
        "EDUCATION",
        "MEDICAL",
        "VENTURE",
        "HOMEIMPROVEMENT",
        "DEBTCONSOLIDATION"
    ]
    loan_grade:  Literal["A", "B", "C", "D", "E", "F", "G"]
    cb_person_default_on_file:  Literal["Y", "N"]

# Ouput validate by the API 
class CreditRiskResponse(BaseModel):      

    # Add probabily field 
    probability: float
    # Add prediction field
    prediction: int