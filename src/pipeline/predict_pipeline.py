# src/pipeline/predict_pipeline.py
import os
import sys
from src.exception import CustomException
from src.logger import logging
from src.utils import load_object
from src.components.data_transformation import DataTransformation  # adjust if your class lives elsewhere

class PredictPipeline:
    def __init__(self):
        try:
            # Update filenames if your vectorizer/model names are different
            preprocessor_path = os.path.join("artifacts", "vectorizer.pkl")
            model_path = os.path.join("artifacts", "model.pkl")

            self.preprocessor = load_object(preprocessor_path)
            self.model = load_object(model_path)
            self.dt = DataTransformation()
        except Exception as e:
            raise CustomException(e, sys)

    def predict(self, features):
        """
        features: either a single message string or list of message strings
        returns: list/array of numeric predictions (0/1)
        """
        try:
            if isinstance(features, (list, tuple)):
                texts = list(features)
            else:
                texts = [features]

            cleaned = [self.dt._clean_text(str(t) if t is not None else "") for t in texts]
            X = self.preprocessor.transform(cleaned)
            preds = self.model.predict(X)
            return preds
        except Exception as e:
            raise CustomException(e, sys)


class CustomData:
    def __init__(self, message: str):
        self.message = message

    def get_data_as_list(self):
        """Return list of messages suitable for pipeline.predict"""
        try:
            return [self.message]
        except Exception as e:
            raise CustomException(e, sys)
