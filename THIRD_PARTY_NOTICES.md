# Third-party components

- [OpenCV](https://opencv.org/) — installed through the pinned contrib Python distribution. The face-detection exercise loads the Haar cascade shipped with that installation.
- [MediaPipe](https://github.com/google-ai-edge/mediapipe) — the original learning exercises use the legacy Solutions APIs for hand, face and pose landmarks. The pinned dependency provides their models; this repository does not train these models.
- [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/) and [Pillow](https://python-pillow.org/) — image arrays, visualization and image loading.

Each dependency is subject to its own license and notices.

The unused standalone Hand Landmarker task bundle and redundant vendored Haar cascade XML were removed from the current working tree. A previously commented Tasks experiment and the original assets remain in the repository's earlier history; this is not a history rewrite. For a new Tasks implementation, obtain the appropriate model directly from the [official MediaPipe documentation](https://ai.google.dev/edge/mediapipe/solutions/guide) and review its terms.

The project-wide license for the learning exercises has not yet been selected.
