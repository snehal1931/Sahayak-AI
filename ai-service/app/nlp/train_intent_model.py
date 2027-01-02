import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate

from app.nlp.preprocessing import clean_text


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = BASE_DIR / "datasets" / "intent_data.csv"
MODEL_FILE = BASE_DIR / "models" / "intent_classifier.pkl"


# Load dataset
df = pd.read_csv(DATA_FILE)

df["text"] = df["text"].apply(clean_text)

X = df["text"]
y = df["intent"]


# Create ML pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            analyzer="char",
            ngram_range=(2, 5)
        )
    ),
    (
        "classifier",
        LogisticRegression(max_iter=1000,class_weight="balanced")
    )
])


# Cross-validation
cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

scoring = {
    "accuracy": "accuracy",
    "precision": "precision_macro",
    "recall": "recall_macro",
    "f1": "f1_macro"
}

scores = cross_validate(
    model,
    X,
    y,
    cv=cv,
    scoring=scoring
)


# Display evaluation results
print("\n========== MODEL EVALUATION ==========")

for metric in scoring:
    values = scores[f"test_{metric}"]

    print(
        f"{metric.capitalize()}: "
        f"{values.mean():.3f}"
    )

print("=======================================")


# Train final model on complete dataset
model.fit(X, y)


# Save trained model
MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(model, MODEL_FILE)

print("\nModel trained and saved successfully!")
print("Model location:", MODEL_FILE)

