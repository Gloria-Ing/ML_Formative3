import requests

url = "http://127.0.0.1:5000/predict"

sample = {
    "annual_income": 10000,
    "debt_to_income_ratio": 2,
    "credit_score": 700,
    "loan_amount": 10000,
    "interest_rate": 0.1,
    "gender": "Male",
    "marital_status": "Married",
    "education_level": "Master's",
    "employment_status": "Unemployed",
    "loan_purpose": "Car",
    "grade_subgrade": "E"
}

response = requests.post(url, json=sample)
print(response.json())
