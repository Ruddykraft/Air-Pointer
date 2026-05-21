# Air-Pointer
Control your mouse cursor using hand gestures and pinch-to-click with Python, OpenCV, and MediaPipe.

## Features

- Real-time hand tracking using webcam input
- Cursor movement through hand gestures
- Pinch gesture detection for left-click actions
- Smooth cursor movement using motion smoothing
- Dynamic screen-to-camera resolution mapping
- Multi-cam support
- Optional webcam image flipping
- Lightweight and responsive implementation

## Technologies Used

- Python
- OpenCV
- MediaPipe
- ctypes
- math

## How It Works

Air-Pointer uses MediaPipe hand landmark detection to track hand movements through a webcam feed.

- Maps a smaller central hand-tracking area to the full screen for comfortable cursor control  
- Thumb and index finger pinch detection is used to perform left mouse clicks  
- Cursor movement is smoothed for better stability and responsiveness  
- Gesture detection runs in real time using webcam input  

When the program starts, the user selects the webcam device by entering 1, 2, 3, etc., and chooses whether to flip the camera feed by typing YES or NO.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Air-Pointer.git
cd Air-Pointer
