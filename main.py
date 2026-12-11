from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "Flower-Image_classfication.keras"
DATASET_DIR = BASE_DIR / "flowers"
IMAGE_SIZE = (128, 128)
DEFAULT_CLASS_NAMES = ("daisy", "dandelion", "rose", "sunflower", "tulip")


def load_class_names():
    if DATASET_DIR.is_dir():
        names = sorted(path.name for path in DATASET_DIR.iterdir() if path.is_dir())
        if names:
            return names
    return list(DEFAULT_CLASS_NAMES)


def load_model(model_path=MODEL_PATH):
    return tf.keras.models.load_model(model_path)


def predict(image, model, class_names):
    rgb_image = image.convert("RGB") if image.mode != "RGB" else image
    resized = rgb_image.resize(IMAGE_SIZE)
    batch = np.expand_dims(np.asarray(resized, dtype=np.float32), axis=0)

    probabilities = model.predict(batch, verbose=0)[0]

    if probabilities.shape[0] == 1:
        positive = float(probabilities[0])
        predicted_index = 1 if positive >= 0.5 else 0
        probabilities = np.array([1.0 - positive, positive], dtype=np.float32)
    else:
        predicted_index = int(np.argmax(probabilities))

    predicted_class = class_names[predicted_index]
    confidence = float(probabilities[predicted_index])
    all_probabilities = {
        name: float(probabilities[index]) for index, name in enumerate(class_names)
    }
    return predicted_class, confidence, all_probabilities
