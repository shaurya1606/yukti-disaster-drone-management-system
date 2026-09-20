# SARION Recovery Status

## Current state
The repository contains a FastAPI Mission-Control prototype with YOLO/OpenCV detection, SQLite persistence, simulated drones, Jinja templates, and an image simulation endpoint. The root launch is documented as `python Mission-Control/run.py`.

## Startup command attempted
From `D:\New folder\Sarion`:

```powershell
python Mission-Control/run.py
```

## First failure

```text
ModuleNotFoundError: No module named 'uvicorn'
```

The failure occurs at the first import in `Mission-Control/run.py`, before the application is imported.

## Suspected cause
The command used the global Python 3.14.7 interpreter, which does not have the Mission-Control dependencies installed. The dependency file is also unpinned, so a clean install may expose Python/package compatibility issues.

## Confirmed cause
The documented command currently runs with an interpreter where `uvicorn` is unavailable. The repository-local virtual environment has not yet been verified as installed or populated.

## Phase 2 result
Python 3.12.10 was installed from the community winget source. A separate `venv-yolo` was created with CPU Torch 2.5.1+cpu, torchvision 0.20.1+cpu, and the pinned project dependencies. Torch imports successfully, CUDA is unavailable as expected, Ultralytics imports, and `Mission-Control/best.pt` loads with class `people`.

## Confirmed prototype result
Real inference on the project-owned `demo\images\sarion_demo.jpg` returns the actual detection count printed by the demo. The demo records survivor targets, generates a route, and produces an offline simulation video. The multipart `/api/simulation/run` endpoint returns HTTP 200 with the actual `survivors_count`.

## Remaining limitations
The demonstration is `SIMULATED / OFFLINE PROTOTYPE`. OpenH264 is unavailable on this machine, but OpenCV falls back to `mp4v` and writes the simulation video. Physical camera and drone control are not verified.
