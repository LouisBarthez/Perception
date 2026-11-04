# Ping-pong ball detection and tracking (OpenCV)

Computer vision lab from the *Perception* course at Polytech Montpellier: find an orange ping-pong ball in an image, then track it in a video, with classic (non-learned) image processing in Python and OpenCV.

## Approach

| Script | What it does |
|---|---|
| `tp1_1.py` | Click on a pixel of the ball: its colour is read in **HSV** (less sensitive to lighting than RGB) and every pixel with a similar colour is highlighted. |
| `tp1_2.py` | Builds a binary **mask** from the colour match, cleans it with **morphological opening and closing** to remove noise, then keeps the **largest contour** and fits a **minimum enclosing circle** (centre + radius of the ball). |
| `tp1_3.py` | Same pipeline on a **video**, frame by frame, with a fixed HSV range (`cv2.inRange`) and a minimum area to reject false detections; shows the frame with the detected circle and the mask side by side. |

The full write-up (in French), with intermediate masks and results, is in `Rapport Perception Louis Barthez.pdf`.

## What I learned

- Why HSV is a better colour space than RGB for colour segmentation under varying light.
- The trade-off of the similarity threshold: too loose picks up the background, too strict misses parts of the ball.
- How morphology (opening / closing) turns a noisy pixel mask into a clean blob that contour detection can use.

## Run

```bash
pip install opencv-python numpy
python tp1_2.py   # needs balle_small.jpg next to the script; click on the ball
python tp1_3.py   # needs balle.mp4; press q to quit
```
