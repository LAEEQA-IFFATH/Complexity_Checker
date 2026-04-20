import joblib
from src.feature_extractor import extract_features

model = joblib.load("model.pkl")

def predict_complexity(code):
    features = extract_features(code)
    prediction = model.predict([features])
    return prediction[0]