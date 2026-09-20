# SARION Final Handoff

## Project status

SARION is a local `SIMULATED / OFFLINE PROTOTYPE` for disaster-response research. It combines real CPU YOLO inference using `Mission-Control/best.pt`, SQLite survivor persistence, route planning, a FastAPI dashboard, Leaflet visualization, and a software-only drone mission simulation. It does not connect to physical drones, verified GPS, thermal sensors, or cloud infrastructure.

## Environment

Validated environment:

- Python `3.12.10`
- Torch `2.5.1+cpu`
- Ultralytics `8.4.156`
- FastAPI `0.141.1`
- Uvicorn `0.53.0`
- SQLModel `0.0.42`
- OpenCV `5.0.0`
- NumPy `2.5.2`

## Start

From the repository root:

```powershell
.\venv-yolo\Scripts\python.exe Mission-Control\run.py
```

## Dashboard

```text
http://127.0.0.1:8000/dashboard
```

## Demo

The one-command presenter flow is:

```powershell
.\venv-yolo\Scripts\python.exe scripts\showcase_demo.py
```

The final verified run produced:

- Detections: `1`
- Survivors: `1`
- Route: `[0, 1]`
- Simulation: successful
- Dashboard: HTTP `200`

## Files to know

- `Mission-Control/run.py`: Uvicorn entrypoint for the local server.
- `Mission-Control/app/main.py`: Creates the FastAPI app, initializes SQLite on startup, mounts static/templates, and defines page routes and `/health`.
- `Mission-Control/app/api/endpoints.py`: Existing status, logs, video-feed, scan, and delivery mission routes.
- `Mission-Control/app/api/simulation.py`: Accepts an uploaded image, invokes the simulation/detection engine, writes survivor records, and returns detection/route/output metadata.
- `Mission-Control/app/services/detector.py`: Existing OpenCV camera/MJPEG streamer with lazy Ultralytics model loading and live detection handling.
- `Mission-Control/app/services/mission/coordinator.py`: Creates survivor records, logs mission events, and runs simulated delivery coordination.
- `Mission-Control/app/services/planner.py`: Provides the nearest-neighbor target ordering used for delivery routes.
- `Mission-Control/app/services/simulation/pathfinding.py`: Provides the A* grid pathfinder used inside image simulation.
- `Mission-Control/app/services/simulation/engine.py`: Runs YOLO on an image, animates scout/delivery state, creates annotated output, and writes the simulation video.
- `Mission-Control/app/models/models.py`: Defines SQLModel `Survivor` and `MissionLog` tables.
- `Mission-Control/app/core/database.py`: Creates the SQLite engine and initializes tables.
- `Mission-Control/app/templates/dashboard.html`: Dashboard upload, detection result, target, map, route, drone, and simulation presentation.
- `Mission-Control/app/templates/layout.html`: Shared page shell, Leaflet/Lucide/Tailwind assets, and dashboard styling.
- `Mission-Control/best.pt`: Trained custom YOLO weights for the `people` class.
- `demo/images/sarion_demo.jpg`: Small project-owned offline demo input.
- `scripts/showcase_demo.py`: Starts the server, runs the real demo, creates stable output artifacts, and opens the dashboard.
- `scripts/demo_detection.py`: Runs real YOLO inference, records survivors, calculates a route, and writes demo outputs.
- `scripts/smoke_test.py`: Verifies CORE, ML, and SIMULATION layers.

## Data flow

```text
Input image
    -> YOLO / best.pt
    -> bounding boxes, classes, confidences
    -> survivor record with prototype-generated coordinates
    -> route through home point and survivor targets
    -> simulated drone mission and video
    -> FastAPI response and dashboard visualization
```

## What is real

- Python/FastAPI backend
- SQLite persistence
- Ultralytics YOLO model loading
- CPU YOLO inference
- Bounding boxes and confidence values
- Survivor record creation
- Route calculation
- A* algorithm inside the image simulation
- Dashboard/API rendering
- Annotated image and video file generation

## What is simulated

- Drone movement
- Drone telemetry and battery state
- Survivor latitude/longitude values in the offline image flow
- Multi-drone coordination
- Mission execution
- Relief delivery
- Simulation video movement

## What is planned

- Physical drone control
- Real GPS telemetry
- Thermal fusion
- Cloud deployment
- Real-world autonomous flight
- Production authentication and fleet infrastructure

## Known limitations

- The demo is offline and uses a project-owned static image.
- Physical cameras and drones are not required or verified for the showcase.
- CPU inference is slower than suitable GPU inference.
- OpenH264 is unavailable on the verified machine; OpenCV falls back to `mp4v`.
- The project is not a production deployment and has no authentication or production fleet safety controls.
