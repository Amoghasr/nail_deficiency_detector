import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import json
import os

# Load your trained model
model = tf.keras.models.load_model('nail_health_model.h5')

# Load class names dynamically from saved file
with open("class_indices.json", "r") as f:
    class_indices = json.load(f)
class_names = {v: k for k, v in class_indices.items()}  # Flip key-value to get index → class name

# Image path
img_path = 'test_images/test_nail.png'

# Predict with error handling
try:
    # Load and preprocess the image
    img = image.load_img(img_path, target_size=(128, 128))  # ✅ Use same size as training
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Make prediction
    prediction = model.predict(img_array)
    predicted_class = np.argmax(prediction)

    print("✅ Prediction Successful!")
    print("Predicted Class:", class_names[predicted_class])

except Exception as e:
    print(f"❌ Error during prediction: {e}")