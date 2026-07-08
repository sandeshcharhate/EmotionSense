import numpy as np
from tensorflow.keras.models import load_model

from src.utils.config import MODEL_PATH
from src.utils.labels import EMOTION_LABELS


class EmotionPredictor:

    def __init__(self):
        self.model = load_model(
            MODEL_PATH,
            compile=False
        )

    def predict(self, face):

        # Predict probabilities
        preds = self.model.predict(face, verbose=0)[0]

        # Highest probability
        idx = np.argmax(preds)

        emotion = EMOTION_LABELS[idx]

        confidence = float(preds[idx])

        # Create probability dictionary
        probabilities = {
            EMOTION_LABELS[i]: float(preds[i])
            for i in range(len(EMOTION_LABELS))
        }

        return emotion, confidence, probabilities