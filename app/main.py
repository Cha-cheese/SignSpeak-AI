import cv2
from camera import Camera

def run():
    camera = Camera()

    while True:
        frame = camera.read_frame()

        cv2.imshow("SignSpeak-AI", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    camera.release()

if __name__ == "__main__":
    run()