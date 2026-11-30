from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from model_service import CreditScoringService
from fastapi.responses import FileResponse
from models import CreditRequest
import joblib
import pandas as pd
import numpy as np
import os
import uvicorn


service = CreditScoringService('../models/credit_scoring_final.joblib')

app = FastAPI(title="Кредитный скоринг")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    with open("./templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/predict")
async def predict(request: CreditRequest):
    result = service.predict(request.dict())
    return {
        "score": int(result[0]),
        "status": "Одобрено" if result == 1 else "Отказано"
    }
    
