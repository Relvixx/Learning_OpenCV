"""Inspect an RGB image and the effect of zeroing each color channel."""
import argparse
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from vision_utils import ROOT


def channel_views(image):
    """Return copies with red, green and blue removed respectively."""
    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError("Expected an RGB image")
    views = []
    for channel in range(3):
        copy = image.copy()
        copy[:, :, channel] = 0
        views.append(copy)
    return views


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", type=Path,
                        default=ROOT / "color_picker.jpg")
    parser.add_argument("--save", type=Path, help="save plot instead of opening a window")
    args = parser.parse_args(argv)
    with Image.open(args.image) as original:
        image = np.array(original.convert("RGB"))
    fig, axes = plt.subplots(2, 2, figsize=(8, 6))
    for ax, view, name in zip(
        axes.flat, [image] + channel_views(image),
        ["Original", "Red removed", "Green removed", "Blue removed"]
    ):
        ax.imshow(view)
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
