# AI Finger Simulator & Recorder ✋🎥

A real-time computer vision project that tracks hand movements and simulates finger positions using **MediaPipe** and **OpenCV**. It also records your session automatically!

## 🚀 Features

- **Real-time Hand Tracking**: Detects hands and fingers with high precision.
- **Skeleton Visualization**: Draws joints and connections directly on the video feed.
- **Auto-Recording**: Automatically saves your session as `finger_simulation_output.avi`.
- **Mirror Mode**: Flips the camera feed for a more natural interaction experience.

## 🛠️ Technologies Used

- **Python 3.x**
- **OpenCV** (Computer Vision)
- **MediaPipe** (Hand Tracking Models)

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Fo2sh88/finger-simulator.git
    cd finger-simulator
    ```

2.  **Install dependencies**:
    ```bash
    pip install opencv-python mediapipe
    ```

## 🎮 How to Run

1.  Run the script:
    ```bash
    python finger_simulator.py
    ```
2.  The webcam will open. Move your hands in front of the camera!
3.  Press **`q`** to quit the application.
4.  Find your recorded video `finger_simulation_output.avi` in the project folder.

## 🔮 Future Improvements

- [ ] Add gesture recognition (e.g., "Thumbs Up" detection).
- [ ] Create a virtual counter for finger taps.
- [ ] Add a "Virtual Paint" mode to draw with your index finger.

---
*Created by [Fo2sh88](https://github.com/Fo2sh88)*
