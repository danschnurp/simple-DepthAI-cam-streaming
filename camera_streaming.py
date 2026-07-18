#!/usr/bin/env python3
import cv2
import depthai as dai
import pyvirtualcam
import sys

print("Starting DepthAI Virtual Camera for macOS...")

# Create pipeline
with dai.Pipeline() as pipeline:
    # Define source and output
    cam = pipeline.create(dai.node.Camera).build(dai.CameraBoardSocket.CAM_A)
    cam_input_q = cam.inputControl.createInputQueue()
    coef = 2
    output_width = int(1920 //coef)
    output_height = int(1080 // coef)
    stream_q = cam.requestOutput((output_width, output_height)).createOutputQueue()

    cam_q_in = cam.inputControl.createInputQueue()

    # Connect to device and start pipeline
    pipeline.start()

    # # Set exposure and focus to center region
    # sensor_width = 4056
    # sensor_height = 3040
    #
    # # Define region size (30% of width/height, as in your original example)
    # roi_width = int(sensor_width * 0.3)
    # roi_height = int(sensor_height * 0.3)
    #
    # # Set the ROI coordinates for the bottom-left corner:
    # # roi_x starts at 0 for the left edge.
    # roi_x = sensor_width // 2
    # # roi_y starts at (sensor_height - roi_height) for the bottom edge.
    # roi_y = sensor_height - roi_height
    #
    ctrl = dai.CameraControl()
    # ctrl.setAutoExposureRegion(roi_x, roi_y, roi_width, roi_height)

    ctrl.setAutoExposureCompensation(6)

    cam_q_in.send(ctrl)
    # print(f"Set center ROI: x={roi_x}, y={roi_y}, w={roi_width}, h={roi_height}")


    def letterbox(frame, target_w, target_h):
        h, w = frame.shape[:2]
        scale = min(target_w / w, target_h / h)
        new_w, new_h = int(w * scale), int(h * scale)
        resized = cv2.resize(frame, (new_w, new_h))
        canvas = cv2.copyMakeBorder(
            resized,
            (target_h - new_h) // 2, (target_h - new_h + 1) // 2,
            (target_w - new_w) // 2, (target_w - new_w + 1) // 2,
            cv2.BORDER_CONSTANT, value=0,
        )
        return canvas

    try:
        with pyvirtualcam.Camera(width=output_width, height=output_height, fps=30, fmt=pyvirtualcam.PixelFormat.BGR) as vcam:
            print(f'Virtual camera started: {vcam.device}')

            while pipeline.isRunning():
                img_hd = stream_q.get()
                frame = img_hd.getCvFrame()
                # frame = frame_raw[:, frame_raw.shape[1] // 2:]
                rotated = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
                frame = letterbox(rotated, output_width, output_height)

                vcam.send(frame)



    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure obs-mac-virtualcam is installed:")
        print("1. Install OBS Studio from obsproject.com")
        print("2. Install obs-mac-virtualcam from github.com/johnboiles/obs-mac-virtualcam")
        print("3. Restart your Mac")
        print("4. Run this script again")
        sys.exit(1)




