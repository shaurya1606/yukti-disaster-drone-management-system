# Changelog

## 2026-09-20 - Prototype recovery

- Added repository-root path handling for model, static, template, and SQLite files.
- Deferred YOLO/Torch loading so core FastAPI pages and APIs can start without a working ML runtime.
- Added `/health` for startup verification.
- Updated Jinja response calls for the installed Starlette API.
- Added a camera-independent smoke test and Windows setup/troubleshooting documentation.
- Confirmed live startup, landing page, health, status, and logs endpoints on the repaired environment.
- Recorded Python 3.14/Torch DLL initialization as an outstanding model-runtime limitation.

## 2026-09-20 - YOLO prototype recovery

- Installed Python 3.12.10 and created isolated `venv-yolo`.
- Pinned the verified CPU ML stack: Torch 2.5.1+cpu, torchvision 0.20.1+cpu, and Ultralytics 8.4.156.
- Verified `best.pt` loading and real CPU inference with 2 detections.
- Added `scripts/demo_detection.py` for real inference, survivor records, route planning, and offline simulation video.
- Expanded `scripts/smoke_test.py` to report CORE, ML, and SIMULATION results independently.
- Verified the multipart simulation API returns 2 survivors and a generated video.
