# Computer Vision Learning Lab

**OpenCV · Python · Image processing · MediaPipe landmarks**

A practical computer vision learning repository by **Rahul Chaudhari**, documenting foundational image operations, classical feature extraction, HSV segmentation and pretrained landmark tracking. The exercises are building blocks for robotic perception, not a production perception system.

[![Host checks](https://github.com/Relvixx/Learning_OpenCV/actions/workflows/checks.yml/badge.svg)](https://github.com/Relvixx/Learning_OpenCV/actions/workflows/checks.yml)

## Learning map

```mermaid
flowchart LR
    A["Images and webcam"] --> B["Pixel operations"]
    B --> C["Color spaces + filtering"]
    C --> D["Edges and contours"]
    C --> E["HSV target isolation"]
    A --> F["Haar cascade"]
    A --> G["Pretrained landmarks"]
    G --> H["Hands / face / pose"]
    D --> I["Robotic perception foundations"]
    E --> I
    H --> I
```

| Topic | Exercise | Input |
|---|---|---|
| RGB channels and pixel arrays | [learaning_pixal.py](learaning_pixal.py) | Image |
| Drawing rectangles, text and polygons | [lec_2.py](lec_2.py) | Generated canvas |
| BGR and HSV pixel inspection | [color_picker.py](color_picker.py) | Image |
| Canny edges and external contours | [coin_counter.py](coin_counter.py) | Image |
| Live capture and loop FPS | [video_capture.py](video_capture.py) | Webcam |
| Live contour count | [webcam_counter.py](webcam_counter.py) | Webcam |
| HSV green target segmentation | [objact_isolate.py](objact_isolate.py) | Webcam |
| Haar cascade face detection | [AI_Face_Detector.py](AI_Face_Detector.py) | Webcam |
| Hand landmarks and finger heuristic | [cv2_mpe.py](cv2_mpe.py) | Webcam |
| Face landmark mesh | [face_track.py](face_track.py) | Webcam |
| Pose landmarks | [pose_track.py](pose_track.py) | Webcam |

The original script filenames are retained for continuity. The interactive [grayscale](Assignments/Assignment_no_1.py) and [drawing](Assignments/assignment_no_2.py) assignments are also preserved.

## Reproduce the environment

Use **Python 3.12** and create a dedicated virtual environment. The original hand, face and pose exercises use the older `mp.solutions` interface, so the dependency file deliberately pins MediaPipe 0.10.21. Do not mix this environment with a modern MediaPipe Tasks project such as the OTTO controller.

```bash
git clone https://github.com/Relvixx/Learning_OpenCV.git
cd Learning_OpenCV
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`. Webcam and interactive image examples require a desktop display.

Only one OpenCV wheel variant is installed: `opencv-contrib-python`, which also satisfies the MediaPipe dependency.

## Run the image exercises

Default sample assets are resolved relative to the repository rather than a particular computer's absolute path.

```bash
.venv/bin/python coin_counter.py
.venv/bin/python color_picker.py
.venv/bin/python learaning_pixal.py
.venv/bin/python lec_2.py
```

Supply another image as a positional argument to the first three image scripts.

Two visualizations support saved output without opening a GUI:

```bash
mkdir -p outputs
.venv/bin/python learaning_pixal.py --save outputs/channels.png
.venv/bin/python lec_2.py --save outputs/drawing.png
```

## Run the webcam exercises

```bash
.venv/bin/python objact_isolate.py
.venv/bin/python cv2_mpe.py
```

All seven webcam scripts accept `--camera 1` to choose another device. Quit with Q or Esc; camera resources are released on exit, including errors and interrupts.

The Haar cascade is loaded from the installed OpenCV package. The MediaPipe examples use the models supplied by the legacy dependency; the unused standalone task bundle is no longer present in the current tree.

## Engineering observations

| Experiment | What it demonstrates | Limitation |
|---|---|---|
| Canny and contour counting | Edge extraction and connected outline selection | External contours are not a reliable semantic coin/object count |
| HSV green segmentation | Color-space thresholding and bounding boxes | Thresholds depend on illumination and target appearance |
| Haar cascade | Classical face detection | Not face recognition or identity verification |
| MediaPipe landmarks | Pretrained geometry estimation | No custom model training or measured accuracy |
| Finger heuristic | Relative landmark-coordinate comparisons | Assumes an upright hand and a particular thumb orientation; not robust to handedness or rotation |
| Webcam FPS | Approximate software loop rate | Not an independently measured latency benchmark |

No hardware performance or accuracy figures are asserted without measurement.

## Automated verification

```bash
.venv/bin/python -m unittest discover -s tests -v
```

The checks cover synthetic image operations, sample image loading, RGB channels, drawing output, safe camera-resource handling with mocks, import behavior, and the legacy hand, face and pose model interfaces on blank images. The [GitHub Actions workflow](https://github.com/Relvixx/Learning_OpenCV/actions/workflows/checks.yml) runs against the pinned dependencies and generates the two saved visualization outputs.

These checks do not establish real-world detection accuracy, live webcam stability or hardware latency.

## Next learning direction

- Quantified target detection and false-positive evaluation.
- Modern MediaPipe Tasks migration as a dedicated experiment.
- ROS 2 camera-message integration and perception node design.

## Author and attribution

**Rahul Chaudhari** · B.Tech, Automation and Robotics

See [third-party notices](THIRD_PARTY_NOTICES.md) for dependencies and model asset handling. The project-wide license is pending; no license is asserted here.
