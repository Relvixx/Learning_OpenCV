"""Classical contour-counting experiment on a still image."""
import argparse
from pathlib import Path
import cv2
from vision_utils import ROOT, load_bgr, edge_contours


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", type=Path, default=ROOT / "coins.jpeg")
    args = parser.parse_args(argv)
    image = cv2.resize(load_bgr(args.image), (800, 600))
    edges, contours = edge_contours(image)
    cv2.drawContours(image, contours, -1, (0, 255, 0), 2)
    print(f"External contours: {len(contours)} (not a verified coin count)")
    try:
        cv2.imshow("Contour experiment", image)
        cv2.imshow("Canny edges", edges)
        cv2.waitKey(0)
    finally:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
