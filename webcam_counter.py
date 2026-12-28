"""Live edge detection and external-contour counting experiment."""
import cv2
from vision_utils import camera_args, camera_session, read_frame, quit_requested, edge_contours


def main(argv=None):
    args = camera_args(__doc__, argv)
    with camera_session(args.camera) as cap:
        while True:
            frame = read_frame(cap)
            edges, contours = edge_contours(frame)
            cv2.drawContours(frame, contours, -1, (0, 255, 0), 2)
            cv2.putText(frame, f"External contours: {len(contours)}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.imshow("Live contours", frame)
            cv2.imshow("Canny edges", edges)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
