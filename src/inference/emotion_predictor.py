import numpy as np
from tensorflow.keras.models import load_model
from src.utils.labels import EMOTION_LABELS
from src.utils.config import MODEL_PATH

class EmotionPredictor:
    def __init__(self):
        self.model = load_model(MODEL_PATH)

    def predict(self, face_img):
        preds = self.model.predict(face_img, verbose=0)
        idx = np.argmax(preds)
        return idx, EMOTION_LABELS[idx]
