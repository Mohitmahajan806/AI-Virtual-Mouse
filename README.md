# 🖱️ AI Virtual Mouse Using Hand Gestures

An **AI Virtual Mouse** that allows you to control your computer mouse using **hand gestures detected through a webcam**.

The project uses **Python, OpenCV, MediaPipe, and PyAutoGUI** to track hand movements and convert specific gestures into mouse actions.

---

## 📌 Project Overview

Traditional computer mice require physical interaction. This project provides a touch-free alternative by using a webcam to detect the user's hand.

The system tracks important hand landmarks using **MediaPipe Hands** and uses the position of the index finger to control the computer cursor.

Specific finger gestures are used to perform mouse clicks.

### 🎯 Current Gestures

| Gesture                | Action       |
| ---------------------- | ------------ |
| ☝️ Index Finger        | Move Mouse   |
| 👍 + ☝️ Thumb + Index  | Left Click   |
| 👍 + 🖕 Thumb + Middle | Right Click  |
| Press `Q`              | Exit Program |

---

# 🚀 Features

* 🖐️ Real-time hand detection
* 🖱️ Touch-free mouse control
* ☝️ Index finger based cursor movement
* 👆 Thumb + Index finger left click
* 🖕 Thumb + Middle finger right click
* 🎯 Cursor boundary control
* 🔄 Smooth cursor movement
* ⏱️ Click delay to prevent repeated clicks
* 📷 Works with a standard webcam
* 🧩 Object-oriented Python implementation
* 📺 Real-time gesture/action display

---

# 🛠️ Technologies Used

## 1. Python

Python is used as the main programming language.

The project uses Python for:

* Hand processing
* Coordinate calculations
* Mouse control
* Camera processing
* Gesture detection
* Application logic

---

## 2. OpenCV

**OpenCV** is used to:

* Access the webcam
* Capture video frames
* Flip the camera image
* Convert BGR images to RGB
* Display the camera feed
* Draw text and visual information
* Display detected hand landmarks

Main module:

```python
import cv2
```

---

## 3. MediaPipe

**MediaPipe Hands** is responsible for detecting and tracking the hand.

MediaPipe provides **21 hand landmarks**.

Some important landmarks used in this project are:

| Landmark          | Number |
| ----------------- | -----: |
| Thumb Tip         |      4 |
| Index Finger Tip  |      8 |
| Middle Finger Tip |     12 |

The project mainly uses these three points for gesture recognition.

```python
thumb = points[4]
index = points[8]
middle = points[12]
```

---

## 4. PyAutoGUI

PyAutoGUI is used to control the actual computer mouse.

It allows the program to:

* Move the cursor
* Perform left clicks
* Perform right clicks

Examples:

```python
pyautogui.moveTo(x, y)
```

```python
pyautogui.click()
```

```python
pyautogui.rightClick()
```

---

## 5. Math

The `math` module is used to calculate the distance between two hand landmarks.

```python
math.hypot(
    p1.x - p2.x,
    p1.y - p2.y
)
```

This distance is used to identify clicking gestures.

---

## 6. Time

The `time` module is used to create a delay between clicks.

This prevents one gesture from generating many clicks continuously.

```python
self.click_delay = 0.7
```

---

# 📂 Project Structure

Recommended project structure:

```text
AI-Virtual-Mouse/
│
├── main.py
├── ai_virtual_mouse.py
├── README.md
└── requirements.txt
```

### `main.py`

Responsible for:

* Starting the camera
* Running the main program loop
* Processing frames
* Displaying the camera window
* Showing the current action
* Closing the program

### `ai_virtual_mouse.py`

Contains the main `AIVirtualMouse` class.

Responsible for:

* MediaPipe initialization
* Hand detection
* Distance calculation
* Cursor movement
* Gesture recognition
* Mouse control
* Resource cleanup

### `README.md`

Contains project documentation.

### `requirements.txt`

Contains the Python libraries required to run the project.

---

# ⚙️ Installation

## Step 1: Install Python

Make sure Python is installed on your computer.

Check the installation:

```bash
python --version
```

or:

```bash
py --version
```

---

## Step 2: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd AI-Virtual-Mouse
```

---

## Step 3: Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

If PowerShell blocks the activation script, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then:

```powershell
venv\Scripts\activate
```

---

# 📦 Install Dependencies

Install the required libraries:

```bash
pip install opencv-python mediapipe pyautogui
```

Or, if using `requirements.txt`:

```bash
pip install -r requirements.txt
```

A simple `requirements.txt` can contain:

```text
opencv-python
mediapipe
pyautogui
```

---

# ▶️ Running the Project

After installing the dependencies, run:

```bash
python main.py
```

You should see:

```text
AI Virtual Mouse Started
Index finger = Move
Thumb + Index = Left Click
Thumb + Middle = Right Click
Press Q to quit
```

A webcam window will open.

---

# 🖐️ How to Use

## 1. Move the Mouse

Raise your index finger and move it around.

The system tracks the index fingertip:

```python
index = points[8]
```

The index position is converted from camera coordinates to screen coordinates.

---

## 2. Left Click

Bring your **thumb and index finger together**.

The program calculates the distance:

```python
distance(thumb, index)
```

If the distance becomes smaller than the defined threshold:

```python
if self.distance(thumb, index) < 0.045:
```

a left click is performed:

```python
pyautogui.click()
```

---

## 3. Right Click

Bring your **thumb and middle finger together**.

The program checks:

```python
if self.distance(thumb, middle) < 0.045:
```

Then it performs:

```python
pyautogui.rightClick()
```

---

# 🧠 How Gesture Detection Works

MediaPipe returns normalized coordinates for every hand landmark.

The coordinates generally range from:

```text
0.0 → 1.0
```

The program calculates the distance between two fingertips.

For example:

```text
Thumb ●
       \
        \  small distance
         \
Index ●
```

When the distance is sufficiently small, the program considers the fingers to be touching.

### Left Click

```text
Thumb + Index
     ↓
Small Distance
     ↓
Left Click
```

### Right Click

```text
Thumb + Middle
     ↓
Small Distance
     ↓
Right Click
```

---

# 🖥️ Cursor Coordinate Mapping

The webcam resolution is different from the computer screen resolution.

The program converts the hand position into screen coordinates.

The calculation is:

```python
x = int(
    (index_tip.x - 0.10)
    / 0.80
    * self.screen_w
)
```

Similarly for the Y coordinate:

```python
y = int(
    (index_tip.y - 0.10)
    / 0.80
    * self.screen_h
)
```

This creates a smaller control region inside the camera frame.

---

# 🎯 Cursor Boundary Control

The program ensures that the cursor doesn't move outside the screen.

```python
x = max(
    0,
    min(self.screen_w - 1, x)
)
```

and:

```python
y = max(
    0,
    min(self.screen_h - 1, y)
)
```

This keeps the cursor within valid screen coordinates.

---

# 🔄 Cursor Smoothing

Raw hand tracking can cause the mouse cursor to shake.

To reduce this, the project uses smoothing:

```python
self.smooth = 5
```

The new position is calculated using the previous position:

```python
new_x = self.prev_x + (
    x - self.prev_x
) / self.smooth
```

and:

```python
new_y = self.prev_y + (
    y - self.prev_y
) / self.smooth
```

This makes cursor movement more stable.

---

# ⏱️ Click Delay

Without a delay, keeping two fingers together could generate many clicks.

The project uses:

```python
self.click_delay = 0.7
```

Before clicking, it checks the time since the previous click:

```python
if time.time() - self.last_left_click > self.click_delay:
```

This prevents accidental repeated clicks.

---

# 🔄 Program Flow

The overall working process is:

```text
Start Program
      ↓
Open Webcam
      ↓
Capture Frame
      ↓
Flip Camera
      ↓
Convert BGR → RGB
      ↓
MediaPipe Hand Detection
      ↓
Find Hand Landmarks
      ↓
Get Thumb / Index / Middle
      ↓
Move Mouse Using Index Finger
      ↓
Check Finger Distances
      ↓
 ┌───────────────┬────────────────┐
 ↓               ↓                ↓
Thumb+Index   Thumb+Middle     No Click
 ↓               ↓                ↓
Left Click    Right Click       Move
      ↓
Display Camera
      ↓
Press Q?
   ↓       ↓
  No      Yes
   ↓       ↓
Repeat    Exit
```

---

# 💻 Main Class

The project uses an object-oriented approach.

```python
class AIVirtualMouse:
```

The class contains all the major functionality.

### Constructor

```python
def __init__(self):
```

Initializes:

* Screen dimensions
* MediaPipe
* Hand detection
* Previous cursor position
* Smoothing
* Click timers
* Click delay

---

# 📌 Important Methods

## `distance()`

Calculates the distance between two landmarks.

```python
def distance(self, p1, p2):
```

---

## `move_mouse()`

Converts the index finger position into screen coordinates and moves the mouse.

```python
def move_mouse(self, index_tip):
```

---

## `check_gestures()`

Checks whether the user is performing:

* Left click
* Right click
* Normal movement

```python
def check_gestures(self, thumb, index, middle):
```

---

## `process_frame()`

Processes every webcam frame.

It:

1. Flips the frame
2. Converts BGR to RGB
3. Detects the hand
4. Extracts landmarks
5. Moves the mouse
6. Checks gestures
7. Draws landmarks

```python
def process_frame(self, frame):
```

---

## `close()`

Closes MediaPipe resources.

```python
def close(self):
    self.hands.close()
```

---

# ⚠️ Important Notes

### Camera Permission

Make sure Python has permission to access your webcam.

### Lighting

The system works better when:

* Your hand is clearly visible
* The room has sufficient lighting
* The background is not extremely cluttered

### Hand Position

Keep your hand reasonably close to the camera.

### Multiple Hands

Currently, the program detects only one hand:

```python
max_num_hands=1
```

---

# 🐛 Troubleshooting

## MediaPipe Not Installed

If you get:

```text
ModuleNotFoundError: No module named 'mediapipe'
```

install it using:

```bash
pip install mediapipe
```

If you are using a virtual environment, make sure the environment is activated before installing.

---

## OpenCV Not Installed

If you get:

```text
ModuleNotFoundError: No module named 'cv2'
```

run:

```bash
pip install opencv-python
```

---

## PyAutoGUI Not Installed

Run:

```bash
pip install pyautogui
```

---

## Camera Not Opening

If the program displays:

```text
Camera could not be opened.
```

check:

* Camera connection
* Camera permissions
* Whether another application is using the camera
* Camera index

You can also try:

```python
cv2.VideoCapture(1)
```

instead of:

```python
cv2.VideoCapture(0)
```

---

# 🔮 Future Improvements

The project can be extended with many additional gestures.

### Possible Features

* 🖱️ Double click
* ✋ Drag and drop
* 👆 Scroll up/down
* 🔊 Volume control
* 💻 Gesture-controlled keyboard
* 📂 Open applications using gestures
* 🔍 Zoom in/out
* ⏯️ Media player controls
* 🤏 Advanced pinch gestures
* ✋ Multi-hand support
* 🧠 Machine-learning based gesture classification

---

# 🎓 Learning Outcomes

This project demonstrates practical concepts from:

### Computer Vision

Understanding how a camera can be used to analyze real-world objects.

### Hand Tracking

Using MediaPipe to identify hand landmarks.

### Coordinate Mapping

Converting camera coordinates into computer screen coordinates.

### Human-Computer Interaction

Creating an interface that allows users to interact with a computer without traditional hardware.

### Python Automation

Using PyAutoGUI to control computer input programmatically.

### Object-Oriented Programming

Organizing the project using a Python class and methods.

### Real-Time Processing

Processing webcam frames continuously while maintaining responsive interaction.

---

# 🔐 Safety Note

This application controls the computer's actual mouse. Avoid running it while performing sensitive operations such as:

* Online banking
* Password entry
* Important file deletion
* System configuration

Close the program by pressing:

```text
Q
```

---

# 📜 License

This project can be used for **educational and personal learning purposes**.

You can modify and extend the project to add your own gesture controls and AI features.

---

# 👨‍💻 Author

**Mohit Mahajan**

Built as a practical project combining:

**Python + Computer Vision + AI + Automation**

---

# ⭐ Future Goal

The goal is to transform this basic virtual mouse into a complete **AI Human-Computer Interaction system**, where hand gestures can control the mouse, keyboard, media, applications, and other computer functions.

If you find this project useful, consider ⭐ **starring the repository** and experimenting with your own gestures!

You can use the first block directly on **LinkedIn** and the second as your repository's **`README.md`**.
