# Disaster Management Mission Control

FastAPI-based mission dashboard for simulated disaster response. It streams a camera feed, runs YOLO-based survivor detection, plans a delivery route, and exposes both a UI and JSON APIs.

## What’s inside

- Real-time video streaming with YOLO detections (people class)
- Simulated scout and delivery drones with basic telemetry and state
- Survivor logging with images and confidence scores backed by SQLite
- Mission planning via a nearest-neighbor TSP heuristic for delivery runs
- Web UI (Jinja2 + static assets) plus REST endpoints
- Image-based simulation endpoint to test detection flow without a camera

## Quick start

```bash
py -3.12 -m venv ..\venv-yolo
..\venv-yolo\Scripts\Activate.ps1
python -m pip install -r Mission-Control\requirements.txt

python Mission-Control\run.py
# open http://127.0.0.1:8000
```

From the repository root, run `..\venv-yolo\Scripts\python.exe scripts\demo_detection.py` for the real CPU YOLO offline prototype. It uses `demo\images\sarion_demo.jpg` and writes stable artifacts to `demo-output`. See the root [SETUP.md](../SETUP.md) and [SHOWCASE.md](../SHOWCASE.md) for the verified workflow.

## Configuration

- Model path: `Mission-Control\best.pt`, resolved from [app/core/config.py](app/core/config.py).
- Camera source: defaults to webcam index 0. Change at [app/services/detector.py](app/services/detector.py#L69) via `VideoStreamer(source=...)` or call `streamer.set_source()` in code.
- Map defaults: center coordinates defined in [app/core/config.py](app/core/config.py#L7-L14).
- Database: SQLite file `mission_control.db` created automatically. Engine is defined in [app/core/database.py](app/core/database.py#L4-L17).

## How it works (high level)

1. App startup creates DB tables and initializes a global video streamer and mission coordinator ([app/main.py](app/main.py#L1-L35)).
2. The streamer reads frames, runs YOLO inference, annotates them, and yields MJPEG chunks ([app/services/detector.py](app/services/detector.py#L1-L144)).
3. For each detected person with confidence > 0.5, the system simulates GPS, saves a crop, and records a survivor entry ([coordinator.add_survivor](app/services/mission/coordinator.py#L16-L51)).
4. The mission planner computes a nearest-neighbor route through survivors ([app/services/planner.py](app/services/planner.py#L1-L38)), and the delivery drone simulation “flies” that path.
5. State is persisted in SQLite via SQLModel models ([app/models/models.py](app/models/models.py#L1-L26)).

## Running

- Dev server: `python run.py` (runs uvicorn with reload on port 8000)
- UI routes:
  - `/` landing page
  - `/dashboard` live map/video dashboard
  - `/mission-brief` mission summary view
  - `/settings` settings panel

## API reference (JSON)

- `GET /api/video_feed` – MJPEG stream of annotated frames
- `GET /api/status` – drone telemetry, survivor list, mission time
- `POST /api/mission/start_scan` – start scout scan and video streaming
- `POST /api/mission/stop_scan` – stop scan/stream
- `POST /api/mission/deploy_delivery` – plan route and run delivery simulation
- `GET /api/logs` – latest mission logs (limit 50)
- `POST /api/simulation/run` – upload an image and optionally run in single-drone mode; returns simulation result ([app/api/simulation.py](app/api/simulation.py#L1-L32))

## Data and persistence

- Survivors and mission logs live in `mission_control.db` (SQLite). Schema in [app/models/models.py](app/models/models.py#L1-L26).
- Captured survivor crops are saved under `app/static/captures` with timestamped filenames.

## File layout (key parts)

- [run.py](run.py#L1-L3) – uvicorn entrypoint
- [app/main.py](app/main.py#L1-L35) – FastAPI app, routes, and lifespan hooks
- [app/services/detector.py](app/services/detector.py#L1-L144) – video capture, YOLO inference, frame streaming
- [app/services/mission/coordinator.py](app/services/mission/coordinator.py#L1-L89) – mission state, survivor management, delivery simulation
- [app/services/planner.py](app/services/planner.py#L1-L38) – TSP nearest-neighbor planner
- [app/api/endpoints.py](app/api/endpoints.py#L1-L55) – main API routes
- [app/api/simulation.py](app/api/simulation.py#L1-L32) – simulation upload API
- [app/core/config.py](app/core/config.py#L1-L15) – app constants and model path
- [app/core/database.py](app/core/database.py#L1-L17) – SQLite engine and session helpers
- [app/templates/](app/templates) – Jinja2 pages; [app/static/](app/static) – JS/CSS/assets

## Common tweaks

- Use a different YOLO model: drop weights in repo root and set `MODEL_PATH` accordingly.
- Use an IP/RTSP camera: pass the URL to `VideoStreamer(source="rtsp://...")` or switch via `set_source`.
- Persist captures elsewhere: change `save_dir` in [app/services/detector.py](app/services/detector.py#L59-L83).

## Troubleshooting

- “Cannot open camera”: check webcam index or RTSP URL; on Windows ensure only one app uses the camera.
- “best.pt not found”: place weights in repo root or update `MODEL_PATH`.
- Slow inference: try a smaller model (e.g., yolov8n) and ensure OpenCV uses the right backend.
- Database locked: stop other running instances; SQLite is single-writer.

## Useful commands

- Format/inspect dependencies: `pip install -r requirements.txt`
- Reset DB (will delete data): `del mission_control.db` (Windows) then rerun the app
- Freeze current env (optional): `pip freeze > requirements.lock.txt`
