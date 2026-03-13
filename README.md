# 🚗 AI Autonomous Perception System

A **real-time AI perception pipeline** that detects objects, estimates distance, detects lanes, and identifies traffic lights using **YOLOv8 and OpenCV**.

This project simulates the **perception module of an autonomous vehicle**.

Part of my **30 Days of AI Projects Challenge**.

---

# 🧠 Features

Real-time webcam object detection using YOLOv8

Distance estimation for detected objects

Lane detection using computer vision

Traffic light detection (Red / Yellow / Green)

Object counting

Real-time video visualization with bounding boxes and labels

---

# 🏗 System Architecture

Camera / Webcam
↓
Frame Capture (OpenCV)
↓
YOLOv8 Object Detection
↓
Distance Estimation
↓
Lane Detection
↓
Traffic Light Detection
↓
Object Counting
↓
Visualization

---

# 📂 Project Structure

yolo-autonomous-perception

│
├── detect.py
├── lane_detection.py
├── distance_estimator.py
├── object_counter.py
├── traffic_light_detector.py
├── requirements.txt
└── README.md

---

# 🧠 Technologies Used

Python

YOLOv8 (Ultralytics)

OpenCV

NumPy

Computer Vision

Deep Learning

---

# ⚙️ Installation

Clone the repository

git clone https://github.com/ShlokMishra110/yolo-autonomous-perception.git

Move into the project folder

cd yolo-autonomous-perception

Install dependencies

pip install -r requirements.txt

---

# ▶️ Run the System

Run the detection script

python detect.py

The webcam will start and show:

• Object detection
• Lane detection
• Traffic light status
• Distance estimation
• Object counts

Press **Q** to exit.

---

# 📊 Example Output

Detected Objects

Person – 2
Bottle – 1
Laptop – 1

Traffic Light: GREEN

Distance Estimates

Person – 2.3m
Bottle – 1.1m

---

# 🚀 Future Improvements

Multi-object tracking (DeepSORT)

Vehicle speed estimation

Integration with CARLA autonomous driving simulator

Deploy as AI perception API

GPU acceleration

---

# 👨‍💻 Author

Shlok Mishra

AI / Machine Learning Enthusiast
Building 30 AI projects to strengthen deep learning and autonomous systems knowledge.
