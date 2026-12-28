"""Interactive grayscale conversion assignment."""
from pathlib import Path
import cv2


def main():
    location = input("Enter your image location: ").strip()
    image = cv2.imread(location)
    if image is None:
        raise SystemExit("Could not load image. Check the path.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    preference = input("Save or show? ").strip().lower()
    if preference == "save":
        file_type = input("Image extension (jpg/png): ").strip().lower().lstrip(".")
        if file_type not in {"jpg", "jpeg", "png"}:
            raise SystemExit("Unsupported image extension.")
        output = Path("gray." + file_type)
        if not cv2.imwrite(str(output), gray):
            raise SystemExit("Image could not be saved.")
        print(f"Saved: {output}")
    elif preference == "show":
        try:
            cv2.imshow("Grayscale", gray)
            cv2.waitKey(0)
        finally:
            cv2.destroyAllWindows()
    else:
        raise SystemExit("Choose save or show.")


if __name__ == "__main__":
    main()
