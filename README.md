# Object Detector
An object detection AI project that uses the YOLO26 model and OpenCV library to predict objects in a live webcam feed

## Tech Stack
- Programming Language: Python
- Computer Vision Libary: OpenCV
- Object Detection Model: yolo26x

## Features
- Detects objects in a live webcam feed
- Labels objects in a live webcam feed
- Displays confidence value for the detected objects
- Displays FPS counter

## How to Run
```bash
pip install -r requirements.txt
python3 -m detect_objects.py
```

A window will open showing your connected webcam feed and the YOLO26 model's inference results. Press the Esc button to close the window and end the program.
