"""Drawing rectangles, text and polygons using NumPy and OpenCV."""
import argparse
from pathlib import Path
import cv2
import numpy as np
import matplotlib.pyplot as plt


def drawing_examples():
    first = np.zeros((500, 500, 3), dtype=np.uint8)
    cv2.rectangle(first, (300, 300), (400, 400), (135, 130, 180), 5)
    cv2.putText(first, "Rahul Chaudhari", (25, 250), cv2.FONT_HERSHEY_COMPLEX,
                1, (80, 140, 240), 2)
    second = np.zeros((500, 500, 3), dtype=np.uint8)
    vertices = np.array([[100, 50], [300, 250], [200, 180], [400, 50]],
                        dtype=np.int32)
    vertices2 = np.array([[450, 250], [309, 439], [140, 404], [140, 96], [309, 61]],
                         dtype=np.int32)
    cv2.polylines(second, [vertices], True, (180, 45, 60), 2)
    cv2.polylines(second, [vertices2], True, (60, 45, 100), 2)
    return first, second


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", type=Path, help="save plot instead of opening a window")
    args = parser.parse_args(argv)
    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    for ax, image, name in zip(axes, drawing_examples(), ["Text and rectangle", "Polygons"]):
        ax.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        ax.set_title(name)
        ax.axis("off")
    fig.tight_layout()
    if args.save:
        fig.savefig(args.save, dpi=120)
    else:
        plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
