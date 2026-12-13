# Object Detector
An object detection AI project that uses a YOLO26 model and OpenCV library to detect objects in a live webcam feed.

## Tech Stack
- Programming Language: Python
- Computer Vision Library: OpenCV
- Object Detection Model: yolo26x

## Features
- Real-time object detection using a webcam
- Bounding boxes, class labels, and confidence scores for detected objects
- Live FPS counter
- Automatic hardware selection: CUDA if GPU is available, CPU if not

## How to Run
### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Script
```bash
python detect_objects.py
```

A window will open showing your connected webcam feed and the YOLO26 model's inference results. Press the Esc button to close the window and end the program.
