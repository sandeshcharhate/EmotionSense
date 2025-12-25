import cv2
import numpy as np
from src.utils.config import IMAGE_SIZE

def preprocess_face(face_img):
    face_img = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    face_img = cv2.resize(face_img, (IMAGE_SIZE, IMAGE_SIZE))
    face_img = face_img / 255.0
    face_img = np.reshape(face_img, (1, IMAGE_SIZE, IMAGE_SIZE, 1))
    return face_img
