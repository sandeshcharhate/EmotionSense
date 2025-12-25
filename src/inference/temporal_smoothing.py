from collections import deque
import numpy as np

class EmotionSmoother:
    def __init__(self, window_size):
        self.window = deque(maxlen=window_size)

    def smooth(self, emotion_index):
        self.window.append(emotion_index)
        return max(set(self.window), key=self.window.count)
