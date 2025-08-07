import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
import os
import json

# Set paths
dataset_path = os.path.join(os.getcwd(), "nail_dataset")  # Make sure this folder contains subfolders like 'healthy_nails', 'vitamin_d_deficiency', etc.

# ImageDataGenerator to load and augment data
datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train_generator = datagen.flow_from_directory(
    dataset_path,
    target_size=(128, 128),
    batch_size=16,
    class_mode='categorical',
    subset='training'
)

val_generator = datagen.flow_from_directory(
    dataset_path,
    target_size=(128, 128),
    batch_size=16,
    class_mode='categorical',
    subset='validation'
)

# Define CNN model
model = models.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(128, 128, 3)),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),

    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(train_generator.num_classes, activation='softmax')  # One output neuron per class
])

# Compile the model
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Train the model
model.fit(train_generator, epochs=10, validation_data=val_generator)

# Save the model
model.save("nail_health_model.h5")
print("✅ Model trained and saved as 'nail_health_model.h5'")



# Save the model
model.save("nail_health_model.h5")
print("✅ Model trained and saved as 'nail_health_model.h5'")

# Save class names
import json
with open("class_indices.json", "w") as f:
    json.dump(train_generator.class_indices, f)

print("✅ Saved class_indices to 'class_indices.json'")