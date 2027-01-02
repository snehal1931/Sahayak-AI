import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

import matplotlib.pyplot as plt

from app.nlp.preprocessing import clean_text


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "datasets" / "intent_data.csv"
OUTPUT_FILE = BASE_DIR / "models" / "confusion_matrix.png"


# Load dataset
df = pd.read_csv(DATA_FILE)

df["text"] = df["text"].apply(clean_text)

X = df["text"]
y = df["intent"]


# Create model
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


# Cross-validation predictions
cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

predictions = cross_val_predict(
    model,
    X,
    y,
    cv=cv
)


# Print classification report
print("\nCLASSIFICATION REPORT")
print(
    classification_report(
        y,
        predictions,
        zero_division=0
    )
)


# Generate confusion matrix
labels = sorted(y.unique())

cm = confusion_matrix(
    y,
    predictions,
    labels=labels
)

print("\nCONFUSION MATRIX")
print(pd.DataFrame(
    cm,
    index=labels,
    columns=labels
))


# Save confusion matrix visualization
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

display.plot(
    cmap="Blues",
    xticks_rotation=45
)

plt.title("Sahayak AI - Intent Classification")
plt.tight_layout()

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

plt.savefig(OUTPUT_FILE, dpi=150)

print("\nConfusion matrix saved at:")
print(OUTPUT_FILE)
