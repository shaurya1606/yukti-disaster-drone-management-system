# Yukti Workspace Overview

This repo contains two main parts:

- **Mission-Control/**: FastAPI-based disaster mission dashboard with YOLO detection, simulated drones, and a web UI.
- **People-counting assets**: Dataset configs and YOLO training runs under `peolpe-counting-1/` and `runs/` plus helper scripts at the root.

## Quick start (Mission-Control app)

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r Mission-Control/requirements.txt
python Mission-Control/run.py
# open http://localhost:8000
```

Key notes:
- Place YOLO weights (e.g., `best.pt`) in the project root or update `Mission-Control/app/core/config.py` (`MODEL_PATH`).
- Default video source is webcam index 0; change in `Mission-Control/app/services/detector.py`.
- SQLite DB `mission_control.db` is created automatically.

## Repository layout (high level)

- `Mission-Control/` – main web app (FastAPI, YOLO streaming, mission planning)
- `peolpe-counting-1/` – dataset and metadata for people-counting
- `runs/` – YOLO training outputs (weights, metrics)
- `checkexternalcam.py` – lists available camera ports via OpenCV
- `main.py` – sample Roboflow dataset download script

## Mission-Control feature highlights

- Live MJPEG video stream with YOLO person detection and annotated frames
- Survivor logging with crops, confidence scores, and simulated GPS
- Simple TSP-based delivery route planner and simulated delivery drone run
- Web UI pages: landing, dashboard, mission brief, settings
- JSON APIs for video feed, mission status, mission control actions, and simulations

For detailed app docs, see [Mission-Control/README.md](Mission-Control/README.md).
