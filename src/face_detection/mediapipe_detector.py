import cv2

class FaceDetector:

    def __init__(self):
        self.detector = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

    def detect(self, image):

        # image is RGB from Streamlit
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

        faces = self.detector.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(50, 50)
        )

        if len(faces) == 0:
            return None

        # Largest face
        faces = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)

        x, y, w, h = faces[0]

        face = image[y:y+h, x:x+w]

        return face, (x, y, w, h)