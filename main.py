import os
import sys
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from src.pipeline.predict_pipeline import PredictPipeline
from src.logger import logging
from src.exception import CustomException

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(
    title="SMS Spam Classifier",
    description="Detect whether an SMS is Spam or Ham",
    version="1.0.0"
)

# Serve static files
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

# Load ML pipeline once
predict_pipeline = PredictPipeline()


class SMSRequest(BaseModel):
    message: str


@app.get("/", response_class=HTMLResponse)
def home():
    try:
        with open(os.path.join(BASE_DIR, "templates", "index.html"), "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except Exception as e:
        raise CustomException(e, sys)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/predict")
def predict_sms(request: SMSRequest):
    try:
        msg = request.message.strip()
        if not msg:
            return {"label": "Unknown", "confidence": None}

        preds = predict_pipeline.predict(msg)
        pred = int(preds[0])

        label = "SPAM" if pred == 1 else "HAM"

        confidence = None
        if hasattr(predict_pipeline.model, "predict_proba"):
            cleaned = predict_pipeline.dt._clean_text(msg)
            proba = predict_pipeline.model.predict_proba(
                predict_pipeline.preprocessor.transform([cleaned])
            )
            confidence = float(proba[0][pred])

        return {
            "label": label,
            "prediction": pred,
            "confidence": confidence
        }

    except Exception as e:
        logging.error(str(e))
        raise CustomException(e, sys)
