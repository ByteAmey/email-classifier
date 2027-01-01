import joblib
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "../saved_models/trained_model.joblib"

vectorizer, model = joblib.load(MODEL_PATH)

app = FastAPI()

class Email(BaseModel):
    text: str

@app.post("/predict")
def predict(email: Email):
    if not email.text.strip():
        return {"error": "Please type an email first."}

    features = vectorizer.transform([email.text])
    prediction = model.predict(features)[0]
    confidence = model.predict_proba(features)[0].max()

    label = "Ham" if prediction == 1 else "Spam"

    return {"label": label, "confidence": round(float(confidence) * 100, 2)}

app.mount("/", StaticFiles(directory=BASE_DIR / "../frontend", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
