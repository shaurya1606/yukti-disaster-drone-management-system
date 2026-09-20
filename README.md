# Yukti Workspace Overview

This repo contains two main parts:

- **Mission-Control/**: FastAPI-based disaster mission dashboard with YOLO detection, simulated drones, and a web UI.
- **People-counting assets**: Dataset configs and YOLO training runs under `peolpe-counting-1/` and `runs/` plus helper scripts at the root.

## Quick start (Windows)

```powershell
py -3.12 -m venv venv-yolo
.\venv-yolo\Scripts\Activate.ps1
python -m pip install -r Mission-Control\requirements.txt
python Mission-Control\run.py
# open http://127.0.0.1:8000
```

Run the camera-independent smoke test with:

```powershell
.\venv-yolo\Scripts\python.exe scripts\smoke_test.py
.\venv-yolo\Scripts\python.exe scripts\demo_detection.py
```

See [SETUP.md](SETUP.md) for setup details and [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for Windows/runtime issues.

## Prototype architecture

```text
Project-owned image
	|
	v
Real YOLO inference with best.pt
	|
	v
Survivor records in SQLite
	|
	v
A* / nearest-neighbor route planning
	|
	v
Simulated drone mission
	|
	v
FastAPI dashboard and map
```

The canonical demo input is `demo\images\sarion_demo.jpg`. Generated showcase artifacts are written to `demo-output\` and ignored by Git.

Key notes:
- YOLO weights are expected at `Mission-Control\best.pt`.
- Default video source is webcam index 0; change in `Mission-Control/app/services/detector.py`.
- SQLite DB `Mission-Control\mission_control.db` is created automatically.

## Capability status

| Capability | Status | Notes |
|---|---|---|
| YOLO survivor detection | PROTOTYPE | Uses the existing model when a compatible Torch runtime is available. |
| FastAPI backend | WORKING | Local Uvicorn server and dashboard routes verified. |
| Database | WORKING | SQLite initialization and status/log queries verified. |
| YOLO model loading | WORKING | `best.pt` loads with the validated environment. |
| Real YOLO inference | WORKING | CPU inference verified with the project-owned demo image. |
| Survivor detection | PROTOTYPE | Detections become survivor records in the offline demo. |
| MJPEG/video | PROTOTYPE | OpenCV streaming exists; camera input requires hardware. |
| A* route planning | WORKING | Route generation verified in the smoke test. |
| Multi-drone simulation | SIMULATED | Software-only drone state and route execution. |
| Mission coordination | SIMULATED | Delivery state is software-only. |
| Real drone control | PLANNED | No physical flight controller integration is present. |
| Thermal fusion | PLANNED | No thermal sensor pipeline is present. |
| Cloud dashboard | PLANNED | Dashboard is local FastAPI/Jinja. |
| Live telemetry | SIMULATED | Telemetry comes from simulated drone objects. |
| Relief delivery | SIMULATED | Delivery state changes are software simulation only. |

## Verified recovery state

The validated environment is Python 3.12.10 with CPU Torch 2.5.1+cpu and Ultralytics 8.4.156. The demo performs real inference and then runs the existing route and drone simulation. It is classified as `SIMULATED / OFFLINE PROTOTYPE`; no physical drone input or control is claimed.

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

# SARION Prototype Demo

## Setup

Use the validated Python 3.12 CPU environment described in [SETUP.md](SETUP.md), then run the dashboard launcher:

```powershell
.\venv-yolo\Scripts\python.exe scripts\showcase_demo.py
```

The launcher starts the existing FastAPI server, checks `/health`, and opens the dashboard at `http://127.0.0.1:8000/dashboard`.

## Showcase workflow

1. Choose an image in **Find survivors** and run YOLO detection.
2. Review the input and real `best.pt` annotated result with detection count and confidence.
3. Inspect survivor targets on the simulated map and in the target panel.
4. Review the generated A* route and open the offline simulation video.
5. Use **Deploy simulated delivery** to exercise the existing mission coordinator.

## What is actually implemented?

### Working

FastAPI, SQLite persistence, YOLO model loading, CPU YOLO inference, survivor detection, and A* route planning.

### Prototype

Survivor lifecycle, mission workflow, and the dashboard presentation layer.

### Simulated

Multi-drone coordination, drone movement, telemetry, mission execution, and relief delivery.

### Planned

Physical drone control, thermal fusion, cloud deployment, real GPS telemetry, and autonomous navigation in the real world.

The complete demonstration is explicitly classified as `SIMULATED / OFFLINE PROTOTYPE`.
