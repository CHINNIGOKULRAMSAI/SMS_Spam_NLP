# main.py
import os
import logging
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from src.pipeline.predict_pipeline import PredictPipeline, CustomData

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="SMS Spam Classifier API", version="1.0.0")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates_dir = os.path.join(BASE_DIR, "templates")  # put index.html here
static_dir = os.path.join(BASE_DIR, "static")

# create static dir if missing and mount
if not os.path.exists(static_dir):
    os.makedirs(static_dir)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# instantiate pipeline once
predict_pipeline = PredictPipeline()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/", response_class=FileResponse)
def serve_home():
    index_path = os.path.join(templates_dir, "index.html")
    if not os.path.exists(index_path):
        raise HTTPException(status_code=404, detail="index.html not found in templates/")
    return FileResponse(index_path)

@app.post("/predict")
async def predict_sms(request: Request):
    """
    Accept flexible payloads:
      - JSON: {"message": "..."} or {"text":"..."}
      - form data (application/x-www-form-urlencoded) with key 'message' or 'text'
    """
    try:
        # try to parse JSON, fallback to form data
        try:
            payload = await request.json()
        except Exception:
            form = await request.form()
            payload = dict(form)

        logger.info(f"/predict received payload: {payload}")

        # accept either key
        msg = None
        if isinstance(payload, dict):
            msg = payload.get("message") or payload.get("text") or payload.get("sms") or payload.get("msg")

        if not msg or not str(msg).strip():
            return JSONResponse(status_code=400, content={"label": "Unknown", "prediction": None, "confidence": None, "error": "Empty message"})

        msg = str(msg).strip()

        data = CustomData(message=msg)
        messages = data.get_data_as_list()
        preds = predict_pipeline.predict(messages)
        pred = int(preds[0])

        # mapping: 1 => SPAM, 0 => HAM
        label = "SPAM" if pred == 1 else "HAM"

        confidence = None
        try:
            if hasattr(predict_pipeline.model, "predict_proba"):
                proba = predict_pipeline.model.predict_proba(predict_pipeline.preprocessor.transform(messages))
                confidence = float(proba[0, pred])
        except Exception as e:
            logger.warning(f"Confidence not available: {e}")
            confidence = None

        return {"label": label, "prediction": pred, "confidence": confidence, "message": msg}

    except Exception as exc:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=500, detail="Internal server error")
