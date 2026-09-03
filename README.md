# Real-Time CV Perception Pipeline

A modular Python perception system that reads a webcam or video, detects and tracks objects
with a pretrained Ultralytics YOLO model and ByteTrack, and emits a small spatial-decision
interface for downstream robotics software. It is designed to run on CPU; a GPU is optional.

## Demo

```bash
python main.py --source 0
python main.py --source assets/demo.mp4
python main.py --source assets/demo.mp4 --target person --confidence 0.5
python main.py --source assets/demo.mp4 --output outputs/annotated.mp4
```

The display includes persistent track IDs, class names, confidence scores, boxes, centroids,
horizontal region boundaries, instantaneous and rolling FPS, reported inference latency, and
the current spatial decision. Press `q` or Escape to stop. A demo video is intentionally not
committed; see [`assets/README.md`](assets/README.md).

## Architecture

```mermaid
flowchart LR
    A[Webcam or video] --> B[OpenCV capture]
    B --> C[YOLO inference + ByteTrack]
    C --> D[TrackedObject records]
    D --> E[Target selection]
    E --> F[Left / center / right decision]
    D --> G[OpenCV annotation]
    F --> G
    H[Runtime metrics] --> G
    G --> I[Preview and optional MP4]
```

The YOLO adapter converts framework results into immutable `TrackedObject` values containing
`class_name`, `confidence`, `bounding_box`, computed `centroid`, and `track_id`. The decision
layer is independent of OpenCV and Ultralytics, making its behavior deterministic and testable.

## Features

- Webcam indices and file-based video sources
- Lightweight `yolo11n.pt` default model with CPU-compatible Ultralytics inference
- ByteTrack persistent IDs through the supported Ultralytics tracking API
- Largest-area target selection, with confidence and track ID as deterministic tie-breakers
- `TARGET_LEFT`, `TARGET_CENTER`, `TARGET_RIGHT`, or `NO_TARGET` output
- Live annotation, clean keyboard/interrupt shutdown, optional MP4 recording
- Instantaneous FPS, rolling-average FPS, and Ultralytics-reported inference latency
- Fixed-frame benchmark command that reports measured values rather than stored claims

This repository implements perception and a structured spatial output. It does **not** implement
path planning, actuation, collision avoidance, or autonomous navigation.

## Technical design

The frame is divided into equal horizontal thirds. Among tracked detections whose class matches
`--target` case-insensitively, the object with the largest bounding-box area is selected as the
most visually prominent target. Its centroid determines the decision region. This heuristic is
simple, explainable, and replaceable without coupling control logic to the model framework.

Tracking uses Ultralytics' `model.track(..., persist=True)` interface with `bytetrack.yaml`.
Model weights are downloaded by Ultralytics on first use unless `--model` points to a local file.

## Installation

Python 3.10 or newer is required.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For tests, linting, and type checks, install `requirements-dev.txt` instead. On a headless host,
use `--no-display`; OpenCV still needs access to a valid camera or video file.

## Usage and CLI options

Run `python main.py --help` (or `cv-perception --help` after installation) for the authoritative
option list. Key options are:

- `--source`: required webcam index or video path
- `--model`: Ultralytics model name/path (default `yolo11n.pt`)
- `--target`: decision target class (default `person`)
- `--confidence`: threshold from 0 to 1 (default `0.35`)
- `--tracker`: Ultralytics tracker configuration (default `bytetrack.yaml`)
- `--output`: optional annotated MP4 path
- `--no-display`: process without a GUI preview
- `--max-frames`: fixed processing limit
- `--log-level`: logging verbosity

Invalid confidence values, camera indices, frame limits, missing files, unavailable capture
devices, and output-writer failures are reported with a non-zero exit status.

## Testing

```bash
pytest
ruff check .
mypy
```

Tests cover centroid/area calculations, exact spatial boundaries, target filtering and
selection, decisions, source parsing, and configuration validation. They deliberately avoid
pretending to validate ML accuracy. GitHub Actions runs all three checks on pushes and pull
requests.

## Benchmarking

Use a locally owned video to measure a fixed number of frames on your own hardware:

```bash
python benchmarks/run_benchmark.py --source assets/demo.mp4 --frames 300
```

The command runs headlessly and prints JSON containing frames processed, mean model-reported
inference latency, and approximate end-to-end FPS. Results are not hard-coded because they vary
with hardware, model caching, input resolution, and scene complexity.

## Repository structure

```text
src/cv_perception/    package: capture, tracking, geometry, decisions, metrics, rendering, pipeline
tests/                deterministic unit tests
benchmarks/           fixed-frame benchmark CLI
assets/               local demo-media instructions
learning_projects/    reserved home for earlier Python exercises
.github/workflows/    automated test, lint, and type-check job
main.py               development entry point
```

## Design tradeoffs

- Bounding-box area is a useful proximity/prominence proxy but not a physical distance estimate.
- Horizontal thirds provide a stable control-facing contract without camera calibration.
- Framework-supported ByteTrack avoids maintaining a custom tracker, at the cost of coupling the
  adapter to Ultralytics result objects.
- Metrics favor useful runtime observability over rigorous isolated hardware benchmarking.
- The first launch may be slower because model weights can be downloaded and initialized.

## Future work

Future extensions could add calibrated depth, trajectory histories, region hysteresis, ROS 2
messages, model/backend injection, and recorded regression fixtures. These are not implemented.

## License

[MIT](LICENSE)
