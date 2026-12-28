"""Headless checks: synthetic images, resource handling and model smoke tests."""
import importlib
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, patch

import cv2
import mediapipe as mp
import numpy as np

from AI_Face_Detector import load_face_cascade
from cv2_mpe import count_fingers
from learaning_pixal import channel_views
from lec_2 import drawing_examples
from vision_utils import (
    ROOT, camera_session, edge_contours, green_mask, load_bgr, pixel_colors, read_frame
)


class ImageTests(unittest.TestCase):
    def test_default_assets_read(self):
        for name in ("coins.jpeg", "color_picker.jpg"):
            with self.subTest(name=name):
                image = load_bgr(ROOT / name)
                self.assertEqual(image.ndim, 3)
                self.assertGreater(image.size, 0)

    def test_missing_image_has_clear_error(self):
        with TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                load_bgr(Path(folder) / "missing.png")

    def test_pixel_bgr_and_hsv(self):
        image = np.array([[[0, 255, 0]]], dtype=np.uint8)
        self.assertEqual(pixel_colors(image, 0, 0), ((0, 255, 0), (60, 255, 255)))

    def test_pixel_outside_image(self):
        with self.assertRaises(ValueError):
            pixel_colors(np.zeros((2, 2, 3), dtype=np.uint8), -1, 0)

    def test_green_mask(self):
        image = np.array([[[0, 255, 0], [0, 0, 255], [0, 0, 0]]], dtype=np.uint8)
        self.assertEqual(green_mask(image).tolist(), [[255, 0, 0]])

    def test_edge_contour(self):
        image = np.zeros((100, 100, 3), dtype=np.uint8)
        image[20:80, 20:80] = 255
        edges, contours = edge_contours(image)
        self.assertGreater(np.count_nonzero(edges), 0)
        self.assertEqual(len(contours), 1)

    def test_blank_image_no_contours(self):
        edges, contours = edge_contours(np.zeros((100, 100, 3), dtype=np.uint8))
        self.assertEqual(np.count_nonzero(edges), 0)
        self.assertEqual(len(contours), 0)

    def test_rgb_channel_views_do_not_mutate_original(self):
        image = np.array([[[12, 34, 56]]], dtype=np.uint8)
        views = channel_views(image)
        self.assertEqual([v.tolist() for v in views],
                         [[[[0, 34, 56]]], [[[12, 0, 56]]], [[[12, 34, 0]]]])
        self.assertEqual(image.tolist(), [[[12, 34, 56]]])

    def test_drawings_are_valid_uint8_images(self):
        for image in drawing_examples():
            self.assertEqual(image.shape, (500, 500, 3))
            self.assertEqual(image.dtype, np.uint8)
            self.assertGreater(np.count_nonzero(image), 0)

    def test_opencv_cascade_loads(self):
        self.assertFalse(load_face_cascade().empty())


class CameraTests(unittest.TestCase):
    def test_camera_is_released_even_on_error(self):
        cap = MagicMock()
        cap.isOpened.return_value = True
        with patch("cv2.VideoCapture", return_value=cap), patch("cv2.destroyAllWindows"):
            with self.assertRaises(RuntimeError):
                with camera_session(0):
                    raise RuntimeError("simulated failure")
        cap.release.assert_called_once()

    def test_failed_camera_is_released(self):
        cap = MagicMock()
        cap.isOpened.return_value = False
        with patch("cv2.VideoCapture", return_value=cap), patch("cv2.destroyAllWindows"):
            with self.assertRaises(RuntimeError):
                with camera_session(0):
                    pass
        cap.release.assert_called_once()

    def test_missing_frame_is_reported(self):
        cap = MagicMock()
        cap.read.return_value = (False, None)
        with self.assertRaises(RuntimeError):
            read_frame(cap)

    def test_import_does_not_open_camera_or_window(self):
        modules = (
            "AI_Face_Detector", "cv2_mpe", "face_track", "pose_track",
            "objact_isolate", "webcam_counter", "video_capture", "coin_counter",
            "color_picker", "learaning_pixal", "lec_2"
        )
        with patch("cv2.VideoCapture") as capture, patch("cv2.imshow") as show:
            for name in modules:
                importlib.reload(importlib.import_module(name))
        capture.assert_not_called()
        show.assert_not_called()


class FingerTests(unittest.TestCase):
    def test_original_upright_axis_heuristic(self):
        points = [SimpleNamespace(x=0.5, y=0.5) for _ in range(21)]
        self.assertEqual(count_fingers(points), 0)
        points[4].x = 0.2
        for index in (8, 12, 16, 20):
            points[index].y = 0.2
        self.assertEqual(count_fingers(points), 5)

    def test_requires_21_landmarks(self):
        with self.assertRaises(ValueError):
            count_fingers([])


class LegacyModelTests(unittest.TestCase):
    def test_hands_model_initializes_and_processes_blank_image(self):
        image = np.zeros((128, 128, 3), dtype=np.uint8)
        with mp.solutions.hands.Hands(static_image_mode=True) as model:
            self.assertTrue(hasattr(model.process(image), "multi_hand_landmarks"))

    def test_face_mesh_initializes_and_processes_blank_image(self):
        image = np.zeros((128, 128, 3), dtype=np.uint8)
        with mp.solutions.face_mesh.FaceMesh(static_image_mode=True) as model:
            self.assertTrue(hasattr(model.process(image), "multi_face_landmarks"))

    def test_pose_initializes_and_processes_blank_image(self):
        image = np.zeros((128, 128, 3), dtype=np.uint8)
        with mp.solutions.pose.Pose(static_image_mode=True) as model:
            self.assertTrue(hasattr(model.process(image), "pose_landmarks"))
