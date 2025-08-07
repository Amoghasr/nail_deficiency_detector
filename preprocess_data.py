import os
import shutil
from sklearn.model_selection import train_test_split

# Step 1: Define your folders
source_dir = "nail_dataset"
target_dir = "processed_data"

# Step 2: Create train/val/test folders
for split in ['train', 'val', 'test']:
    for label in os.listdir(source_dir):
        path = os.path.join(target_dir, split, label)
        os.makedirs(path, exist_ok=True)

# Step 3: Split and move files
for label in os.listdir(source_dir):
    images = os.listdir(os.path.join(source_dir, label))
    train_imgs, test_imgs = train_test_split(images, test_size=0.2, random_state=42)
    val_imgs, test_imgs = train_test_split(test_imgs, test_size=0.5, random_state=42)

    for img in train_imgs:
        shutil.copy(
            os.path.join(source_dir, label, img),
            os.path.join(target_dir, 'train', label, img)
        )
    for img in val_imgs:
        shutil.copy(
            os.path.join(source_dir, label, img),
            os.path.join(target_dir, 'val', label, img)
        )
    for img in test_imgs:
        shutil.copy(
            os.path.join(source_dir, label, img),
            os.path.join(target_dir, 'test', label, img)
        )

print("✅ Images split into train/val/test")



