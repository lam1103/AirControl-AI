import cv2

from .infrastructure.camera.opencv_camera import OpenCVCamera

camera = OpenCVCamera()

if not camera.open():
    raise RuntimeError("Không mở được webcam")

try:
    while camera.is_opened():
        frame = camera.read()
        if frame is None:
            break

        cv2.imshow("AirControl AI", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    camera.release()
    cv2.destroyAllWindows()
