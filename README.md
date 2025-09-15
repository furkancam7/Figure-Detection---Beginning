# FigureDetect-Beginning

A simple computer vision project for capturing and processing images using OpenCV.

## Features

- Captures 50 frames from webcam
- Converts images to grayscale
- Saves images to `positive/` folder
- Real-time preview window

## Requirements

- Python 3.x
- OpenCV (`pip install opencv-python`)

## Usage

1. Run the script:
   ```bash
   python 1_first_step.py
   ```

2. The program will:
   - Open your default camera
   - Capture 50 frames
   - Save them as `p0.jpg`, `p1.jpg`, ..., `p49.jpg` in the `positive/` folder
   - Press 'q' to quit early

## Output

Images are saved in the `positive/` directory as grayscale JPEG files.

## Notes

- Make sure your camera is connected and not being used by other applications
- The program will create the `positive/` folder automatically if it doesn't exist
