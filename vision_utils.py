"""Small reusable helpers for the original computer-vision exercises."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent


def load_bgr(path):
    image = cv2.imread(str(path))
    if image is None:
        raise ValueError(f"Could not read image: {path}")
    return image


def edge_contours(image):
    """Original grayscale, blur, Canny and external-contour pipeline."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 15, 100)
    contours, _ = cv2.findContours(
        edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    return edges, contours


def pixel_colors(image, x, y):
    """Return BGR and HSV values at a valid image coordinate."""
    if not (0 <= x < image.shape[1] and 0 <= y < image.shape[0]):
        raise ValueError("Pixel coordinates are outside the image")
    bgr = image[y, x]
    hsv = cv2.cvtColor(np.uint8([[bgr]]), cv2.COLOR_BGR2HSV)[0, 0]
    return tuple(map(int, bgr)), tuple(map(int, hsv))


def green_mask(image):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    return cv2.inRange(
        hsv, np.array([35, 30, 30], dtype=np.uint8),
        np.array([85, 255, 255], dtype=np.uint8)
    )


def camera_args(description, argv=None):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--camera", type=int, default=0, help="camera index")
    args = parser.parse_args(argv)
    if args.camera < 0:
        parser.error("--camera must be nonnegative")
    return args


@contextmanager
def camera_session(index):
    """Open a webcam only at runtime and release it on every exit path."""
    cap = cv2.VideoCapture(index)
    try:
        if not cap.isOpened():
            raise RuntimeError(f"Unable to open camera index {index}")
        yield cap
    finally:
        cap.release()
        try:
            cv2.destroyAllWindows()
        except cv2.error:
            pass


def read_frame(cap):
    success, frame = cap.read()
    if not success or frame is None:
        raise RuntimeError("Camera stopped delivering frames")
    return frame


def quit_requested():
    return (cv2.waitKey(1) & 0xFF) in (ord("q"), 27)
