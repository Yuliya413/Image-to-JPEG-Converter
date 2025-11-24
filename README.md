# Image to JPEG Converter

Desktop GUI application for batch image conversion to JPEG format.  
Solo project.

## Stack
- Python 3
- Tkinter (GUI framework)
- Pillow (image processing)
- PyInstaller (executable packaging)
- threading (for non-blocking operations)
- JSON (settings persistence)

## Features
- Batch processing of multiple formats (PNG, BMP, GIF, TIFF, WEBP, JPG)
- Automatic resizing (min 800x600, max 1280px)
- Quality compression to fit under 10MB
- Dark/light theme toggle
- Window size and theme saving
- Multithreaded conversion (UI remains responsive)
- DPI awareness for Windows

## Installation
Install dependencies:
```bash
pip install pillow pyinstaller
```
## How to Run
Bashpython main.py

## How to Build Executable
Bashpyinstaller main.spec
Produces ImageConverter.exe in dist/ folder.

## Screenshots
![Main Interface Light](screenshots/light.png)
![Main Interface Dark](screenshots/dark.png)# Image-to-JPEG-Converter
