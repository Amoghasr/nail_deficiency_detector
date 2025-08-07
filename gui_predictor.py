import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
from keras.models import load_model
from keras.preprocessing import image
import json

# Load class names dynamically
with open('class_indices.json', 'r') as f:
    class_indices = json.load(f)

# Reverse the mapping from index to class name
class_names = {v: k for k, v in class_indices.items()}

# Load the trained model
model = load_model('nail_health_model.h5')

# Prediction function
def predict_image(file_path):
    try:
        img = image.load_img(file_path, target_size=(128, 128))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0
        predictions = model.predict(img_array)
        predicted_class_index = np.argmax(predictions[0])
        predicted_class_name = class_names[predicted_class_index]
        return predicted_class_name
    except Exception as e:
        return f"Error: {str(e)}"

# GUI App
def upload_and_predict():
    file_path = filedialog.askopenfilename()

    if file_path:
        # Show the image
        img = Image.open(file_path)
        img = img.resize((128, 128))
        img_tk = ImageTk.PhotoImage(img)
        image_label.configure(image=img_tk)
        image_label.image = img_tk

        # Predict and display result
        result = predict_image(file_path)
        result_label.config(text=f"Prediction: {result}", font=("Helvetica", 18), fg="blue")

# Tkinter window
root = tk.Tk()
root.title("Nail Deficiency Detector")

# Image display label
image_label = tk.Label(root)
image_label.pack(pady=10)

# Button
upload_btn = tk.Button(root, text="Upload Nail Image", command=upload_and_predict, font=("Helvetica", 14))
upload_btn.pack(pady=10)

# Result display
result_label = tk.Label(root, text="", font=("Helvetica", 18), fg="white", bg="#f5f0f0")
result_label.pack(pady=10)

# Start GUI loop
root.mainloop()