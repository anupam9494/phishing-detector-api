from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import pandas as pd
from features import extract_features 

app = FastAPI()

# CRITICAL: This allows your WordPress site to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows any website to access this API
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the fine-tuned XGBoost model
model = joblib.load('final_phishing_model.pkl')

@app.get("/")
def home():
    return {"message": "Phishing Detection API is Online"}


@app.get("/predict")
def predict(url: str):
    # Extract features from user input
    features = extract_features(url)

    # Convert to DataFrame (matching the training format)
    df_input = pd.DataFrame([features])
    
    # Make prediction
    prediction = int(model.predict(df_input)[0])
    
    return {
        "url": url,
        "is_phishing": prediction,
        "result": "Phishing" if prediction == 1 else "Legitimate"
    }