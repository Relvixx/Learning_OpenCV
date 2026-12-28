"""Haar cascade face detection on a local webcam."""
from pathlib import Path
import cv2
from vision_utils import camera_args, camera_session, read_frame, quit_requested


def load_face_cascade():
    cascade_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
    cascade = cv2.CascadeClassifier(str(cascade_path))
    if cascade.empty():
        raise RuntimeError(f"Could not load cascade: {cascade_path}")
    return cascade


def main(argv=None):
    args = camera_args(__doc__, argv)
    cascade = load_face_cascade()
    with camera_session(args.camera) as cap:
        while True:
            frame = read_frame(cap)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
            for x, y, w, h in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f"Faces: {len(faces)}", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow("Face Detector", frame)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
