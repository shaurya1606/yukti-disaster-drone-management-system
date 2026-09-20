# SARION Prototype Architecture

SARION is a local FastAPI/Jinja prototype. The image analysis is real software inference; the drone mission, locations, telemetry, and delivery are simulated.

```text
User
 |
 v
SARION Dashboard
 |
 v
FastAPI Backend
 |
 +-- Detection API
 |      |
 |      v
 |    YOLO / Mission-Control/best.pt
 |      |
 |      v
 |    Survivor Detection
 |
 +-- Survivor Records
 |      |
 |      v
 |    SQLite
 |
 +-- Mission / Simulation
 |      |
 |      +-- Route Planner
 |      +-- Simulated Drone State
 |      +-- A* Pathfinding in Image Simulation
 |
 +-- Output Artifacts
        +-- Annotated Image
        +-- Simulation Video
```

## Components

| Component | Responsibility | Input | Output | Technology | Classification |
|---|---|---|---|---|---|
| Dashboard | Presents system status, detections, targets, map, route, and simulation links | HTTP responses and user-uploaded image | HTML view and browser actions | Jinja, JavaScript, Leaflet | Real software UI |
| FastAPI backend | Serves pages and JSON endpoints | HTTP requests, uploads | HTML, JSON, MJPEG, static files | FastAPI, Uvicorn | Real software |
| Detection API | Accepts an image and starts the existing simulation/detection flow | Multipart image | Detection metadata, survivor count, annotated image URL, video URL, route | FastAPI, OpenCV | Real software endpoint |
| YOLO model | Detects the trained `people` class in an image | Image pixels | Bounding boxes, class IDs, confidences | Ultralytics YOLO and `best.pt` | Real CPU inference |
| Survivor records | Persists detected targets and confidence/location fields | Detection-derived coordinates and confidence | SQLite survivor rows | SQLModel, SQLite | Real software persistence; coordinates are simulated |
| Route planner | Orders home and survivor points with a nearest-neighbor route | Coordinate list | Ordered point indices | Python planner | Real software heuristic |
| A* pathfinding | Finds an image-grid path during the offline image simulation | Open grid, start, end | Pixel-grid path | NumPy and Python | Real software algorithm inside simulation |
| Drone state | Tracks scout/delivery mode, battery, position, and task | Mission commands | Simulated telemetry | Python `SimulatedDrone` | Simulated |
| Simulation engine | Animates search/delivery state and writes a video | Input image and detections | MP4 video and result metadata | OpenCV | Simulated |
| SQLite database | Stores survivor and mission log records | SQLModel entities | Local database file | SQLite | Real local persistence |
| Output artifacts | Makes results inspectable after a run | Annotated frames and simulation frames | `demo-output/detection.jpg`, `demo-output/simulation.mp4` | OpenCV/filesystem | Real files from simulated workflow |

## Runtime flow

1. The presenter runs `scripts/showcase_demo.py` or opens the dashboard.
2. An image is sent to `POST /api/simulation/run`.
3. Ultralytics loads `Mission-Control/best.pt` and performs CPU inference.
4. Person detections become survivor records with prototype-generated coordinates.
5. The planner returns an ordered route through the home point and survivor targets.
6. The simulation engine animates scout and delivery state and writes a video.
7. The dashboard displays the API result, map markers, route, logs, and video link.

## Explicit boundary

This version does not control a physical drone, read verified GPS, fuse thermal imagery, deploy to the cloud, or perform real-world autonomous flight. It is a `SIMULATED / OFFLINE PROTOTYPE`.
