import cv2
import numpy as np


def preprocess(face):

    gray = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

    gray = cv2.resize(gray, (48, 48))

    gray = gray.astype("float32") / 255.0

    gray = np.expand_dims(gray, axis=-1)

    gray = np.expand_dims(gray, axis=0)

    return gray