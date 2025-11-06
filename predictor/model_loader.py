# predictor/model_loader.py
import os
import tensorflow as tf
import tensorflow_addons as tfa 
from django.conf import settings

_model = None
_labels = None

def get_model():
    global _model
    if _model is None:
        model_path = os.path.join(settings.BASE_DIR, 'model', 'EfficientNetB0-100-(224 X 224)- 98.40.h5')
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}")

        # Register custom objects
        custom_objects = {
            'F1_score': tfa.metrics.F1Score(num_classes=100, average='macro')
        }

        _model = tf.keras.models.load_model(model_path, custom_objects=custom_objects)
    return _model

def get_labels():
    global _labels
    if _labels is None:
        from model.labels import SPORTS_LABELS
        _labels = SPORTS_LABELS
    return _labels