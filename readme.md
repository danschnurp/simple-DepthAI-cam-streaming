# Use OAK - 1 as Your Web Camera
Simple python script to stream the depthai camera output as a virtual camera using pyvirtualcam.

## Requirements
- Python 3.11+
- DepthAI SDK 
- PyVirtualCam

## Installation
```
pip install -r requirements.txt
```

If you use MacOS, you need to install `obs-mac-virtualcam`

## Usage
1. Run the python script
2. use `obs-mac-virtualcam` to stream the virtual camera

optional: you can create apple shell script to run the python script automatically when you start your Mac or run it manually like normal application.
```
tell application "Terminal"
    activate
    do script "source ~/PycharmProjects/simple-DepthAI-cam-streaming/venv/bin/activate && python  ~/PycharmProjects/DL-lectures-stuff/luxonis/camera_streaming.py"
end tell
```