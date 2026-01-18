
# AI Snake Game - Hand Tracking 🐍

An innovative Snake Game built with Python that utilizes **Computer Vision** to allow players to control the snake using hand gestures instead of a keyboard. This project leverages **OpenCV** and the **cvzone** library for real-time hand tracking.

## 🌟 Features

* **Hand Gesture Control:** Uses the `HandTrackingModule` to track the tip of the index finger as the snake's head.
* **Dynamic Graphics:** Supports transparent PNG images for food items using `cvzone.overlayPNG`.
* **Game Logic:**
* The snake grows in length every time it consumes food.
* Real-time score tracking is displayed on the screen.
* **Collision Detection:** Game Over is triggered if the snake head touches its own body.


* **Reset Capability:** Press the **'r'** key to restart the game after a Game Over.

## 🛠 Prerequisites

To run this application, you need Python installed along with the following libraries:

```bash
pip install opencv-python
pip install cvzone
pip install numpy

```

## 📂 Project Structure

* `main.py`: The primary script containing the game logic and camera setup.
* `donut.png`: The image file used as the snake's food.

## 🚀 How to Play

 **Run the script:**
```bash
python main.py

```


## 📝 Technical Overview

* **Hand Tracking:** The `HandDetector` is configured with a detection confidence of 0.8 and a limit of one hand to ensure stable control.
* **Snake Growth:** The snake is rendered as a series of points connected by lines. When food is eaten, the `allowedLength` variable increases.
* **Self-Collision:** The game uses `cv2.pointPolygonTest` to check if the current head position intersects with previous body coordinates.
