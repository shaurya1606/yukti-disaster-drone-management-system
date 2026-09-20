# SARION Interview Q&A

Answers describe the current repository, not a future production system.

## Architecture

### Why FastAPI?
It provides a small Python HTTP service for the existing HTML dashboard, JSON APIs, multipart image upload, and streaming response. It fits the prototype without adding a separate frontend service.

### Why SQLite?
The prototype stores survivor and mission-log rows locally with minimal setup. SQLite is adequate for a single-user offline demonstration; a production deployment would need a more deliberate persistence and concurrency design.

### Why YOLO?
The existing project already uses Ultralytics YOLO and a trained `best.pt` model for object detection. Keeping it preserves the trained model and current detection path.

### Why A*?
The simulation engine uses A* on an image grid to create a pixel path. It is a familiar pathfinding algorithm and is sufficient for the current open-grid simulation. The mission planner also uses a nearest-neighbor ordering for target points.

### How does a detection become a survivor record?
`POST /api/simulation/run` runs inference, maps each detected class-0 box to prototype latitude/longitude values, and calls the existing mission coordinator. The coordinator writes a `Survivor` row through SQLModel.

### How does the mission flow work?
The upload produces detections and records. The API builds a point list containing the delivery home point and survivors, computes an ordered route, and the existing simulation engine generates the offline mission video.

### Why simulation instead of real drones?
No physical flight controller, aircraft connection, or verified GPS input exists in this repository. Simulation gives a repeatable offline demonstration without claiming hardware capability.

## Computer Vision

### What does YOLO detect?
The loaded custom model exposes the `people` class. The prototype treats class ID 0 as a survivor candidate.

### What does confidence mean?
It is the model's confidence score for a predicted class and bounding box. It is not a guarantee that a person is actually a survivor.

### What is a bounding box?
It is the model's rectangular pixel coordinates around a detected object: left, top, right, and bottom.

### How is the custom model loaded?
The model path is derived from the application root as `Mission-Control/best.pt`. The detection and simulation services load Ultralytics lazily so the web app can report health before an inference request.

### What happens when there is no detection?
The result contains zero detections and zero new survivor records. The simulation can still produce its visual output, but there are no survivor targets to route to.

### Why CPU inference?
The validated environment uses `torch==2.5.1+cpu`. CPU execution is slower than a suitable GPU but makes the student prototype reproducible without GPU hardware.

## Backend

### How does the upload endpoint work?
The browser sends a multipart image to `POST /api/simulation/run`. The server writes a temporary file under the simulation directory, processes it, and removes the temporary input after the request.

### How are files handled?
The uploaded image is temporary. The generated annotated image and video are stored under the static simulation output directory and exposed through mounted static URLs. The CLI demo copies stable presentation outputs to `demo-output`.

### How are results returned?
The API returns JSON containing job ID, survivor count, detection metadata, image size, annotated image URL, video URL, and route indices.

### How is the annotated image generated?
Ultralytics renders the inference result with `results[0].plot()`, and OpenCV writes the resulting image to the job output directory.

### How is the simulation video produced?
The existing simulation engine creates frames with OpenCV, attempts `avc1`, and falls back to `mp4v` when OpenH264 is unavailable. The current machine uses the fallback.

## Path Planning

### Why A*?
A* is used for the image-grid movement portion of the simulation. It combines path cost with a Euclidean heuristic and supports eight neighboring directions.

### What is the heuristic?
The current heuristic is Euclidean distance between the current grid position and the goal.

### What does the route represent?
The API route is an ordered list of point indices beginning at the delivery home point. It is a prototype target ordering, not a geospatial flight plan.

### What happens when a path is blocked?
A* returns no path when bounds or obstacle checks fail. The current simulation uses an open grid for its normal demo path.

## Database

### What information is stored for a survivor?
The `Survivor` model stores ID, latitude, longitude, confidence, status, detection timestamp, and optional image path.

### Why SQLite for this prototype?
It is local, simple to initialize, and sufficient for a single-machine demonstration. Production scale would require stronger persistence, concurrency, backup, and access-control decisions.

## Scaling

### What would you change if SARION had 1,000 drones?
The current prototype cannot support that requirement as-is. A future architecture would likely separate inference, mission coordination, and telemetry, use a production database and message broker, add authentication/RBAC and observability, and introduce explicit fleet scheduling and safety controls. Those are future design considerations, not current features.

## Reliability

### What happens if YOLO fails?
The API returns an HTTP 500 with the underlying error detail, while the server's traceback remains available for diagnosis. Core health and non-inference routes are designed to start without eagerly loading the model.

## Performance

### What is the current bottleneck?
CPU YOLO inference and synchronous simulation video generation are the main demo costs. The current workflow favors repeatability and clarity over throughput.

## Security

### What security issues would exist in a real deployment?
The current prototype has no authentication, authorization, upload policy, transport-security design, rate limiting, audit strategy, or production secrets management. It should remain local and offline until those concerns are addressed.
