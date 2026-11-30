from pydantic import BaseModel

class CreditRequest(BaseModel):
    person_age: int
    person_income: float
    loan_amnt: float
    person_emp_exp: int
    loan_int_rate: float
    loan_percent_income: float
    cb_person_cred_hist_length: float
    credit_score: int
    person_gender: str
    person_education: str
    person_home_ownership: str
    loan_intent: str
    previous_loan_defaults_on_file: str