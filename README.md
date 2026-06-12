# Computer Vision Assignment

This repository contains solutions for the Computer Vision / OpenCV assignment using Python, OpenCV, NumPy, and MediaPipe.

## 📌 Questions Covered

### Q1. Virtual Drawing Board using Hand Gestures
- Hand tracking using MediaPipe
- Draw on a virtual canvas using index finger movement
- Save drawing as PNG image

### Q2. Webcam Feed with FPS Counter
- Capture live webcam feed
- Display real-time FPS
- Save image on key press

### Q3. Noise Removal and Pixel Calculation
- Load image using OpenCV
- Apply Gaussian Blur for noise reduction
- Calculate total number of pixels
- Save processed image

### Q4. Webcam Processing and Channel Operations
- Correct webcam mirroring effect
- Resize frame to half resolution
- Convert frame to grayscale
- Create four-view display:
  - Original Feed
  - Vertical Flip
  - HSV Feed
  - Red Channel Only
- Split and merge image channels

### Q5. Color Channel Manipulation
- Split image into Blue, Green, and Red channels
- Remove Green channel
- Merge remaining channels
- Save processed image

### Q6. Real-Time Blur and Edge Detection
- Convert webcam feed to grayscale
- Apply Gaussian Blur
- Control blur intensity using keyboard:
  - `W` → Increase Blur
  - `S` → Decrease Blur
- Apply Canny Edge Detection

### Q7. LED Toggle using Pinch Gesture
- Hand tracking using MediaPipe
- Detect pinch gesture (Thumb + Index Finger)
- Toggle LED state:
  - Red → OFF
  - Green → ON


## Technologies Used

- Python 3.x
- OpenCV
- NumPy
- MediaPipe


## Installation

Install the required libraries:

pip install opencv-python
pip install numpy
pip install mediapipe


## How to Run

Run any question file individually:

python Q1.virtual drawing.py

Example:

python Q2.fps capture.py
python Q3.noise removal.py


## Author

Sourajit Badajena

B.Tech Computer Science

University-->Veer Surendra Sai University Of Technology,Burla,Sambalpur