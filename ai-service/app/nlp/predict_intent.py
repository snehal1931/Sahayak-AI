import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

import joblib

from app.nlp.preprocessing import clean_text


BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_FILE = BASE_DIR / "models" / "intent_classifier.pkl"

model = joblib.load(MODEL_FILE)


def predict_intent(text: str):

    cleaned_text = clean_text(text)

    prediction = model.predict([cleaned_text])[0]

    probabilities = model.predict_proba([cleaned_text])[0]

    confidence = max(probabilities)

    return {
        "input": text,
        "intent": prediction,
        "confidence": round(float(confidence), 3)
    }


if __name__ == "__main__":

    test_queries = [
        "I want financial help for my education",
        "माझ्यासाठी कोणत्या सरकारी योजना आहेत?",
        "Mala yojnesathi apply karaycha aahe",
        "क्या मैं इस स्कॉलरशिप के लिए आवेदन कर सकती हूं?",
        "What papers should I upload?",
        "माझे उत्पन्न या योजनेसाठी चालेल का?",
        "Show me scholarships for engineering students",
        "मुझे सरकारी योजनाओं की जानकारी चाहिए"
    ]

    print("\n========== UNSEEN QUERY TESTING ==========\n")

    for query in test_queries:

        result = predict_intent(query)

        print("Input:", result["input"])
        print("Predicted intent:", result["intent"])
        print("Confidence:", result["confidence"])
        print("----------------------------------------")

