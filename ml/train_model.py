from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import IsolationForest
import joblib
import os

# Check if training file exists
if not os.path.exists("data/training_logs.txt"):
    print("❌ training_logs.txt not found!")
    exit()

# Read logs
with open("data/training_logs.txt", "r", encoding="utf-8") as f:
    logs = [line.strip() for line in f if line.strip()]

print(f"Training samples: {len(logs)}")

if len(logs) == 0:
    print("❌ No training data found!")
    exit()

# Convert text into vectors
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(logs)

print("Vector Shape:", X.shape)

# Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.10,
    random_state=42
)

model.fit(X)

# Save model and vectorizer
joblib.dump(model, "ml/model.pkl")
joblib.dump(vectorizer, "ml/vectorizer.pkl")

print("\n✅ Model Trained Successfully!")
print("✅ model.pkl saved")
print("✅ vectorizer.pkl saved")