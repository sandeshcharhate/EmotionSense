import cv2
from src.face_detection.mediapipe_detector import FaceDetector
from src.preprocessing.preprocess_face import preprocess_face
from src.inference.emotion_predictor import EmotionPredictor
from src.inference.temporal_smoothing import EmotionSmoother
from src.feedback.voice_feedback import VoiceFeedback
from src.utils.config import SMOOTHING_WINDOW, VOICE_COOLDOWN

# Initialize modules
face_detector = FaceDetector()
emotion_model = EmotionPredictor()
smoother = EmotionSmoother(SMOOTHING_WINDOW)
voice = VoiceFeedback(VOICE_COOLDOWN)

cap = cv2.VideoCapture("http://192.168.31.57:8080/video")


print("🎥 EmotionSense++ Started. Press Q to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    faces = face_detector.detect(frame)

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]
        if face.size == 0:
            continue

        processed = preprocess_face(face)
        idx, emotion = emotion_model.predict(processed)
        stable_idx = smoother.smooth(idx)

        emotion_text = emotion
        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
        cv2.putText(frame, emotion_text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)

        voice.speak(emotion_text)

    cv2.imshow("EmotionSense++", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
