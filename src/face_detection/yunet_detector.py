import cv2
import os


class FaceDetector:

    def __init__(self):

        model_path = os.path.join(
            os.path.dirname(__file__),
            "../../models/face_detection/face_detection_yunet_2023mar.onnx"
        )

        self.detector = cv2.FaceDetectorYN.create(
            model=model_path,
            config="",
            input_size=(320, 320),
            score_threshold=0.8,
            nms_threshold=0.3,
            top_k=5000
        )

    def detect(self, image):

        h, w = image.shape[:2]

        self.detector.setInputSize((w, h))

        _, faces = self.detector.detect(image)

        if faces is None:
            return None

        # Select the largest detected face
        faces = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)

        x, y, bw, bh = faces[0][:4].astype(int)

        x = max(0, x)
        y = max(0, y)

        face = image[y:y + bh, x:x + bw]

        return face, (x, y, bw, bh)