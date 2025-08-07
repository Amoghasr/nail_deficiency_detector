  Project  Contains:
	•	train_model.py – code to train the machine learning model
	•	preprocess_data.py – handles image preprocessing
	•	predict_nail.py – runs predictions on nail images (likely the GUI part)
	•	image_scraper.py – for downloading/scraping nail images from the web
	•	nail_model.h5 – saved trained model
	•	nail_dataset/ – dataset with categorized images (e.g., vitamin_d, vitamin_b, etc.)
	•	test_images/ – sample images for prediction/testing
	•	venv/ – your Python virtual environment (now ignored)
	•	 some GUI code using tkinter or cv2.imshow 


 # 🧠 Nail Deficiency Detector

A machine learning project that detects possible vitamin deficiencies by analyzing human nail images.

## 🔧 Features
- Classifies nail images into categories like Normal, Vitamin D Deficiency, etc.
- Built using TensorFlow, OpenCV, and custom preprocessing.
- Simple GUI for selecting and analyzing nail images.
- Works on both macOS and Windows (see platform notes below).

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Amoghasr/nail_deficiency_detector.git
cd nail_deficiency_detector



2. Create a Virtual Environment
Mac/Linux:

python3 -m venv venv
source venv/bin/activate

Windows:
python -m venv venv
venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

How to Run the GUI
python predict_nail.py

Windows (IMPORTANT )
	•	Windows sometimes blocks image display in OpenCV or GUI input popups.
	•	If GUI windows do not open:
	•	Make sure you’re not using WSL (use real Windows Python).
	•	Use pythonw instead of python for GUI scripts:

pythonw predict_nail.py

Project Structure
nail_deficiency_detector/
├── nail_dataset/
│   ├── normal_nails/
│   ├── vitamin_d/
│   └── ...
├── test_images/
├── train_model.py
├── predict_nail.py
├── preprocess_data.py
├── image_scraper.py
├── nail_model.h5
├── .gitignore
└── README.md

Notes for Windows Users
	•	If OpenCV GUI doesn’t show images: install opencv-python-headless instead.
	•	For GUI apps (tkinter, cv2.imshow), prefer running scripts via pythonw.
	•	Always activate your virtual environment using:
venv\Scripts\activate



