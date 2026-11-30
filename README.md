# Кредитный скоринг

Учебный проект с моделью LightGBM, которая предсказывает статус кредитной заявки по доходу, кредитной истории и другим полям анкеты. Прогноз можно получить через веб-форму или API на FastAPI.

## Запуск

Нужен Python 3.12. На macOS для LightGBM также нужен OpenMP (`brew install libomp`).

Выполните команды из корня проекта. Сервис загрузит готовую модель из `models/credit_scoring_final.joblib`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd api
python -m uvicorn main:app
```

[Веб-форма](http://127.0.0.1:8000/) и [документация Swagger](http://127.0.0.1:8000/docs) доступны после запуска.

## Пример запроса

`POST /predict` принимает поля заявки в JSON. В `loan_percent_income` передаётся отношение суммы кредита к доходу. Значение `0.3` соответствует 30%.

```bash
curl http://127.0.0.1:8000/predict \
  -H 'Content-Type: application/json' \
  -d '{
    "person_age": 30,
    "person_income": 50000,
    "loan_amnt": 15000,
    "person_emp_exp": 5,
    "loan_int_rate": 10.5,
    "loan_percent_income": 0.3,
    "cb_person_cred_hist_length": 3.5,
    "credit_score": 700,
    "person_gender": "male",
    "person_education": "Master",
    "person_home_ownership": "RENT",
    "loan_intent": "PERSONAL",
    "previous_loan_defaults_on_file": "No"
  }'
```

Сервис возвращает класс в поле `score`. Класс `1` соответствует статусу «Одобрено», класс `0` соответствует статусу «Отказано». Ответ на запрос выше выглядит так.

```json
{
  "score": 1,
  "status": "Одобрено"
}
```

## Данные и обучение

Исходный CSV содержит 45 000 записей. Целевая переменная `loan_status` показывает статус заявки. [Исходный CSV](data/raw/loan_data.csv), [датасет на Kaggle](https://www.kaggle.com/datasets/taweilo/loan-approval-classification-data)

Для повторного обучения установите JupyterLab (`python -m pip install jupyterlab`) и запустите `jupyter lab` из папки `notebooks/`. Выполните ноутбуки по порядку.

1. Анализ данных и выбросов. [01_eda.ipynb](notebooks/01_eda.ipynb)
2. Подготовка признаков и сохранение обработанного CSV. [02_preprocessing.ipynb](notebooks/02_preprocessing.ipynb)
3. Сравнение логистической регрессии, Random Forest, LightGBM, XGBoost и CatBoost. Подбор параметров LightGBM через `RandomizedSearchCV` и калибровка вероятностей. [03_train_models.ipynb](notebooks/03_train_models.ipynb)
4. Расчёт метрик готовой модели. [04_model_metrics.ipynb](notebooks/04_model_metrics.ipynb)

## Результаты

Метрики LightGBM на отложенной тестовой выборке из 8 999 записей (20% данных после подготовки).

| Метрика | Значение |
| --- | ---: |
| ROC-AUC | 0.9797 |
| Accuracy | 0.9401 |
| Precision | 0.9047 |
| Recall | 0.8165 |
