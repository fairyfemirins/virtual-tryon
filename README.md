# AI Virtual Try-On

An open-source AI-powered app to virtually try on clothes using photos.

## Features
- Upload a photo of yourself and a clothing item.
- AI superimposes the clothing onto your photo.
- Preview and download the result.

## Tech Stack
- **Backend:** Flask (Python)
- **AI/ML:** OpenCV + MediaPipe (mock logic for demo)
- **Frontend:** HTML/CSS/JS (Bootstrap)

## Setup
1. Clone the repo:
   ```bash
   git clone https://github.com/femirins/virtual-tryon.git
   cd virtual-tryon
   ```

2. Install dependencies:
   ```bash
   pip install flask opencv-python mediapipe numpy
   ```

3. Run the app:
   ```bash
   python3 app.py
   ```

4. Open `http://localhost:5000` in your browser.

## How It Works
1. **Pose Estimation:** MediaPipe detects body landmarks.
2. **Clothing Warping:** OpenCV warps the clothing to fit the body.
3. **Overlay:** The warped clothing is superimposed onto the user's photo.

## Demo
![Demo](docs/demo.gif) *(Add a GIF of the app in action)*

## License
MIT © Femirins