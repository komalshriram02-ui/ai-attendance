import dlib
import numpy as np
import face_recognition_models as models
from PIL import Image

detector = dlib.get_frontal_face_detector()
shape_predictor = dlib.shape_predictor(models.pose_predictor_model_location())
encoder = dlib.face_recognition_model_v1(models.face_recognition_model_location())


def get_face_embeddings(image_file):
    image = np.array(Image.open(image_file).convert("RGB"))
    embeddings = []
    for face in detector(image, 1):
        shape = shape_predictor(image, face)
        embedding = encoder.compute_face_descriptor(image, shape)
        embeddings.append(list(embedding))
    return embeddings


def is_same_face(known, new, threshold=0.55):
    distance = np.linalg.norm(np.array(known) - np.array(new))
    return distance < threshold