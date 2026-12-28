"""Legacy MediaPipe Face Mesh learning exercise."""
import cv2
import mediapipe as mp
from vision_utils import camera_args, camera_session, read_frame, quit_requested


def main(argv=None):
    args = camera_args(__doc__, argv)
    mesh = mp.solutions.face_mesh
    drawing = mp.solutions.drawing_utils
    draw_spec = drawing.DrawingSpec(thickness=1, circle_radius=1)
    with camera_session(args.camera) as cap, mesh.FaceMesh(
        max_num_faces=1, min_detection_confidence=0.5
    ) as face_mesh:
        while True:
            frame = read_frame(cap)
            result = face_mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            for face in result.multi_face_landmarks or []:
                drawing.draw_landmarks(frame, face, mesh.FACEMESH_TESSELATION,
                                       draw_spec, draw_spec)
            cv2.imshow("Face landmark mesh", frame)
            if quit_requested():
                break


if __name__ == "__main__":
    main()
