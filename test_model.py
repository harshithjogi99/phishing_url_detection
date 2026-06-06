import joblib

# 1. Load the saved brain
model = joblib.load('phishing_model.pkl')

# 2. Recreate our clue extractor
def extract_features(url):
    features = [len(url), url.count('.'), 1 if "@" in url else 0, 1 if "https" in url else 0]
    while len(features) < 15:
        features.append(0)
    return [features]

# 3. Test a completely new link!
test_url = "google.com"
features = extract_features(test_url)

prediction = model.predict(features)[0]

if prediction == 1:
    print(f"WARNING: The AI thinks '{test_url}' is a PHISHING link!")
else:
    print(f"SUCCESS: The AI thinks '{test_url}' is SAFE.")