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

def get_face_and_eye_ratio(image_file):
    image_file.seek(0)
    image = np.array(Image.open(image_file).convert("RGB"))
    faces = detector(image, 1)
    if len(faces) != 1:
        return None

    shape = shape_predictor(image, faces[0])
    points = np.array([(p.x, p.y) for p in shape.parts()])

    def ratio(eye):
        height = np.linalg.norm(eye[1] - eye[5]) + np.linalg.norm(eye[2] - eye[4])
        width = np.linalg.norm(eye[0] - eye[3])
        return height / (2 * width)

    eye_ratio = (ratio(points[36:42]) + ratio(points[42:48])) / 2
    embedding = list(encoder.compute_face_descriptor(image, shape))
    return embedding, eye_ratio