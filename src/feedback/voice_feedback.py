import pyttsx3
import time

class VoiceFeedback:
    def __init__(self, cooldown):
        self.engine = pyttsx3.init()
        self.last_time = 0
        self.cooldown = cooldown

    def speak(self, emotion):
        now = time.time()
        if now - self.last_time > self.cooldown:
            self.engine.say(f"You look {emotion}")
            self.engine.runAndWait()
            self.last_time = now
