#!/usr/bin/env python3
import depthai as dai
import pyvirtualcam
import sys

print("Starting DepthAI Virtual Camera for macOS...")

# Create pipeline
with dai.Pipeline() as pipeline:
    # Define source and output
    cam = pipeline.create(dai.node.Camera).build(dai.CameraBoardSocket.CAM_A)

    # set Auto Exposure Compensation -9 (darkest) and for 9 more light sensitivity
    cam.initialControl.setAutoExposureCompensation(2)

    # set smaller resolution for better FPS
    coef_divider = 3
    fps = 20
    output_width = int(1920 // coef_divider)
    output_height = int(1080 // coef_divider)
    # connect this config with previous step
    stream_q = cam.requestOutput(
        (output_width, output_height),
        type=dai.ImgFrame.Type.BGR888i,
        fps=fps,
    )

    # set horizontal flip to left is right  and the right is the left
    manip = pipeline.create(dai.node.ImageManip)
    manip.initialConfig.addFlipHorizontal()
    # connect this config with previous step
    stream_q.link(manip.inputImage)


    # final step before streaming
    cam_q_in = manip.out.createOutputQueue()
    # start pipeline
    pipeline.start()

    try:
        with pyvirtualcam.Camera(width=output_width,
                                 height=output_height,
                                 fps=fps,
                                 fmt=pyvirtualcam.PixelFormat.BGR
                                 ) as vcam:
            print(f'Virtual camera started: {vcam.device}')

            while pipeline.isRunning():
                img_hd = cam_q_in.get()
                frame  = img_hd.getCvFrame()
                vcam.send(frame)



    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure obs-mac-virtualcam is installed:")
        print("1. Install OBS Studio from obsproject.com")
        print("2. Install obs-mac-virtualcam from github.com/johnboiles/obs-mac-virtualcam")
        print("3. Restart your Mac")
        print("4. Run this script again")
        sys.exit(1)