"""Legacy MediaPipe hand landmarks and an upright-hand finger heuristic."""
import cv2
import mediapipe as mp
from vision_utils import camera_args, camera_session, read_frame, quit_requested


def count_fingers(landmarks):
    """Original axis-comparison exercise, not a handedness-aware classifier."""
    if len(landmarks) != 21:
        raise ValueError("Expected 21 hand landmarks")
    thumb = landmarks[4].x < landmarks[2].x
    others = [
        landmarks[tip].y < landmarks[joint].y
        for tip, joint in zip((8, 12, 16, 20), (6, 10, 14, 18))
    ]
    return int(thumb) + sum(others)


def main(argv=None):
    args = camera_args(__doc__, argv)
    mp_hands = mp.solutions.hands
    drawing = mp.solutions.drawing_utils
    with camera_session(args.camera) as cap, mp_hands.Hands(
        min_detection_confidence=0.5, min_tracking_confidence=0.5
    ) as hands:
        while True:
            frame = read_frame(cap)
            result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            for index, hand in enumerate(result.multi_hand_landmarks or []):
                drawing.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
                count = count_fingers(hand.landmark)
                cv2.putText(frame, f"Hand {index + 1}: {count}", (10, 35 + 28 * index),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.imshow("Hand landmarks and finger heuristic", frame)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
