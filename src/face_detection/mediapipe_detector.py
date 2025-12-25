import mediapipe as mp
import cv2

mp_face = mp.solutions.face_detection

class FaceDetector:
    def __init__(self):
        self.detector = mp_face.FaceDetection(model_selection=0, min_detection_confidence=0.6)

    def detect(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.detector.process(rgb)

        faces = []
        if results.detections:
            h, w, _ = frame.shape
            for det in results.detections:
                bbox = det.location_data.relative_bounding_box
                x = int(bbox.xmin * w)
                y = int(bbox.ymin * h)
                bw = int(bbox.width * w)
                bh = int(bbox.height * h)
                faces.append((x, y, bw, bh))
        return faces
