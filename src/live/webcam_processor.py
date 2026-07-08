import av
import cv2

from streamlit_webrtc import VideoProcessorBase

from src.predict import predict_emotion


class EmotionProcessor(VideoProcessorBase):

    def recv(self, frame):

        img = frame.to_ndarray(format="bgr24")

        # Convert BGR -> RGB
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        emotion, confidence, emoji, feedback, output, probabilities = predict_emotion(rgb)

        # Convert back to BGR for display
        output = cv2.cvtColor(output, cv2.COLOR_RGB2BGR)

        return av.VideoFrame.from_ndarray(output, format="bgr24")