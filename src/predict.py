import cv2

from src.face_detection.yunet_detector import FaceDetector
from src.preprocessing.preprocess import preprocess
from src.inference.emotion_predictor import EmotionPredictor
from src.feedback.emotion_feedback import get_feedback
from src.utils.emojis import EMOJIS

detector = FaceDetector()
predictor = EmotionPredictor()


def predict_emotion(image):

    result = detector.detect(image)

    if result is None:
        return (
            "No Face",
            0.0,
            "❌",
            "No face detected. Please face the camera.",
            image,
            {}
        )
    face, (x, y, w, h) = result

    face = preprocess(face)

    emotion, confidence, probabilities = predictor.predict(face)

    emoji = EMOJIS.get(emotion, "🙂")

    feedback = get_feedback(emotion)

    # Convert RGB -> BGR for OpenCV drawing
    output = cv2.cvtColor(image.copy(), cv2.COLOR_RGB2BGR)

    # Green bounding box
    cv2.rectangle(
        output,
        (x, y),
        (x + w, y + h),
        (255, 255, 0),   # Bright RED in RGB
        3              # Thick border
    )

    # Green text
    cv2.putText(
        output,
        f"{emotion} ({confidence*100:.1f}%)",
        (x, max(30, y - 10)),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (255, 255, 0),   # Bright RED
        2
    )

    # Convert BGR -> RGB before displaying in Streamlit
    output = cv2.cvtColor(output, cv2.COLOR_BGR2RGB)


    return emotion, confidence, emoji, feedback, output, probabilities