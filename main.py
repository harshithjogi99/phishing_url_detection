from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import time

app = FastAPI()

# Enable CORS so your Chrome Extension can talk to the backend safely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load your trained model brain
model = joblib.load('phishing_model.pkl')

class URLRequest(BaseModel):
    url: str

def extract_features(url):
    features = [len(url), url.count('.'), 1 if "@" in url else 0, 1 if "https" in url else 0]
    while len(features) < 15:
        features.append(0)
    return [features]

@app.post("/predict")
async def predict_url(request: URLRequest):
    start_time = time.time()
    
    features = extract_features(request.url)
    prediction = model.predict(features)[0]
    
    latency_ms = (time.time() - start_time) * 1000
    
    return {
        "url": request.url,
        "classification": "Malicious" if prediction == 1 else "Safe",
        "latency_ms": round(latency_ms, 2)
    }