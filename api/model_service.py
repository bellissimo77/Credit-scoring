import joblib
import pandas as pd
import numpy as np

class CreditScoringService:
    def __init__(self, model_path: str):
        self.model = joblib.load(model_path)
    
    def predict(self, data: dict) -> dict:
        df = pd.DataFrame([data])
        df['log_income'] = np.log1p(df['person_income'])
        df = df.drop(columns='person_income')
        

        result = self.model.predict(df)

        return result