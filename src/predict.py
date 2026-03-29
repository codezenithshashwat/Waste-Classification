import os
import sys
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "waste_cnn_model.h5")

print("Loading model from:", MODEL_PATH)
bio_model= load_model(MODEL_PATH, compile= False)
# rec_model= load_model("")