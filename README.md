# EmotionSense – AI-Based Real-Time Emotion Detection System

EmotionSense is a **computer vision and deep learning–based system** designed to detect human emotions in real time using facial expressions. The project leverages **Convolutional Neural Networks (CNNs)** and **OpenCV / MediaPipe** for face detection and emotion classification. It is developed as an **advanced academic project** suitable for a **Final Year B.Tech (AI & ML / CSE)** program.

---

## 📌 Project Overview
Human emotions play a crucial role in communication, learning, healthcare, and mental well-being. EmotionSense aims to bridge the gap between human emotions and intelligent systems by automatically recognizing facial expressions and providing real-time feedback.

The system captures live video from a camera, detects faces, preprocesses facial regions, predicts emotions using a trained deep learning model, and displays the emotion label instantly.

---

## 🎯 Objectives
- Detect human faces in real time using a camera feed
- Classify facial expressions into predefined emotion categories
- Provide real-time visual feedback
- Build a modular, scalable, and deployable AI system
- Demonstrate practical application of computer vision and deep learning

---

## 🧠 Emotion Categories
The system currently supports the following emotions:
- Angry
- Disgust
- Fear
- Happy
- Sad
- Surprise
- Neutral

---

## 🛠️ Tech Stack

### Programming Language
- Python 3.10

### Libraries & Frameworks
- TensorFlow / Keras (Deep Learning)
- OpenCV (Computer Vision)
- MediaPipe (Face Detection)
- NumPy
- Pandas
- Matplotlib

---

## 🏗️ Project Architecture

EmotionSense/
├── src/
│   ├── face_detection/
│   │   └── mediapipe_detector.py
│   ├── inference/
│   │   └── emotion_predictor.py
│   ├── utils/
│   │   └── preprocess.py
│   └── config.py
│
├── models/
│   └── emotion_model.keras
│
├── data/
│   └── raw/        # (ignored in GitHub)
│
├── detect_emotion.py
├── train_model.py
├── requirements.txt
├── .gitignore
└── README.md

---

## 📊 Dataset
- **FER-2013 Dataset** (Facial Expression Recognition)
- Dataset contains grayscale facial images of size 48x48
- Dataset is **not included** in this repository due to GitHub file size limits

📌 You must download the dataset manually or via Kaggle API.

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone https://github.com/sandeshcharhate/EmotionSense.git
cd EmotionSense
```

### 2️⃣ Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 🔹 Train the Model
```bash
python train_model.py
```

### 🔹 Run Real-Time Emotion Detection
```bash
python detect_emotion.py
```

Ensure your camera is connected and accessible.

---

## 📈 Results
- Training Accuracy: ~70%
- Validation Accuracy: ~54%
- Real-time emotion detection with low latency

> Performance may vary depending on lighting conditions, camera quality, and facial orientation.

---

## 🚧 Challenges Faced
- Low validation accuracy due to dataset imbalance
- Real-time performance optimization
- Lighting and occlusion issues
- Large dataset handling in GitHub

---

## 🔮 Future Enhancements
- Attention-based CNN or Vision Transformers
- Emotion intensity estimation
- Multimodal emotion recognition (face + voice)
- Mobile app integration
- Cloud deployment using Flask / FastAPI

---

## 🎓 Academic Relevance
- Suitable for **Final Year Project**
- Covers AI, ML, Deep Learning, and Computer Vision
- Demonstrates real-world AI deployment

---

## 👤 Author
**Sandesh Charhate**  
B.Tech CSE (AI & ML)  
Indian Institute of Information Technology, Nagpur

---

## 📜 License
This project is intended for academic and educational purposes.

---

⭐ If you find this project useful, please star the repository!

