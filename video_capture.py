"""Webcam capture and approximate per-frame loop rate."""
import time
import cv2
from vision_utils import camera_args, camera_session, read_frame, quit_requested


def main(argv=None):
    args = camera_args(__doc__, argv)
    with camera_session(args.camera) as cap:
        previous = None
        while True:
            frame = read_frame(cap)
            current = time.perf_counter()
            delta = current - previous if previous is not None else 0
            previous = current
            fps = 1 / delta if delta > 0 else 0
            cv2.putText(frame, f"Loop FPS: {fps:.1f}", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow("Video capture", frame)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
