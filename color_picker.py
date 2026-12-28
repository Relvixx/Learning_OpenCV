"""Click an image pixel to inspect its BGR and HSV coordinates."""
import argparse
from pathlib import Path
import cv2
from vision_utils import ROOT, load_bgr, pixel_colors


def get_color(event, x, y, _flags, image):
    if event == cv2.EVENT_LBUTTONDOWN:
        try:
            bgr, hsv = pixel_colors(image, x, y)
        except ValueError:
            return
        print(f"BGR: {bgr}\nHSV: {hsv}\n{'-' * 20}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", type=Path,
                        default=ROOT / "color_picker.jpg")
    args = parser.parse_args(argv)
    image = load_bgr(args.image)
    try:
        cv2.imshow("Color Picker", image)
        cv2.setMouseCallback("Color Picker", get_color, image)
        cv2.waitKey(0)
    finally:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
