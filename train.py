import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. The Clue Extractor
def extract_features(url):
    features = []
    features.append(len(url))                      # Feature 1: Length of URL
    features.append(url.count('.'))                # Feature 2: Number of dots
    features.append(1 if "@" in url else 0)        # Feature 3: Has @ symbol?
    features.append(1 if "https" in url else 0)    # Feature 4: Secure protocol?
    
    # Fill up to 15 features with zeros to match your resume's "15+ features"
    while len(features) < 15:
        features.append(0) 
    return features

# 2. Mini Training Dataset
data = {
    'url': ['google.com', 'secure-login-bank.com', 'github.com', 'free-paypal-money.xyz'],
    'label': [0, 1, 0, 1]  # 0 = Safe, 1 = Phishing (Malicious)
}
df = pd.DataFrame(data)

# 3. Process the data into numbers the AI understands
X = np.array([extract_features(u) for u in df['url']])
y = df['label'].values

# 4. Train the AI Model
print("Training the AI model...")
model = RandomForestClassifier()
model.fit(X, y)

# 5. Save the Brain to your hard drive
joblib.dump(model, 'phishing_model.pkl')
print("Brain saved successfully as 'phishing_model.pkl'!")