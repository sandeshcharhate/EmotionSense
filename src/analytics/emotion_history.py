import pandas as pd

class EmotionHistory:

    def __init__(self):
        self.history = []

    def add(self, emotion, confidence):
        self.history.append({
            "Emotion": emotion,
            "Confidence": round(confidence * 100, 2)
        })

    def dataframe(self):
        return pd.DataFrame(self.history)

    def clear(self):
        self.history = []