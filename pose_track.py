"""Legacy MediaPipe Pose learning exercise."""
import cv2
import mediapipe as mp
from vision_utils import camera_args, camera_session, read_frame, quit_requested


def main(argv=None):
    args = camera_args(__doc__, argv)
    pose_module = mp.solutions.pose
    drawing = mp.solutions.drawing_utils
    with camera_session(args.camera) as cap, pose_module.Pose(
        static_image_mode=False, min_detection_confidence=0.5
    ) as pose:
        while True:
            frame = read_frame(cap)
            result = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            if result.pose_landmarks:
                drawing.draw_landmarks(
                    frame, result.pose_landmarks, pose_module.POSE_CONNECTIONS,
                    drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
                    drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
                )
            cv2.imshow("Pose Tracking", frame)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
