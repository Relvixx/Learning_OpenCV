"""HSV segmentation and green-target contour isolation."""
import cv2
from vision_utils import camera_args, camera_session, read_frame, quit_requested, green_mask


def main(argv=None):
    args = camera_args(__doc__, argv)
    with camera_session(args.camera) as cap:
        while True:
            frame = read_frame(cap)
            mask = green_mask(frame)
            result = cv2.bitwise_and(frame, frame, mask=mask)
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                if cv2.contourArea(contour) > 500:
                    x, y, w, h = cv2.boundingRect(contour)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(frame, "Green target", (x, max(15, y - 10)),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.imshow("Original frame", frame)
            cv2.imshow("Green mask", mask)
            cv2.imshow("Green objects", result)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
