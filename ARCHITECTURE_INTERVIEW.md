# SARION Architecture Interview Guide

## Architecture

### Explain SARION in 30 seconds.

SARION is a local disaster-response prototype. A project image is analyzed by a custom Ultralytics YOLO model, detections become SQLite survivor records, a route is calculated, and a simulated drone mission is visualized through a FastAPI dashboard. The inference is real software; the drone operation is simulated.

### Explain SARION in 2 minutes.

The user opens the Jinja/Leaflet dashboard or runs the showcase launcher. The dashboard or upload demo sends an image to FastAPI. The simulation service loads `best.pt`, runs CPU inference, extracts boxes, classes, and confidences, and returns an annotated image. Class-0 `people` detections are converted into survivor records through the mission coordinator. The API builds a point list containing the delivery home location and saved survivors, calculates an ordered route, and runs the existing OpenCV simulation engine. The dashboard shows status, survivor targets, simulated map markers, route state, logs, and the generated video. The prototype deliberately does not claim physical drone, GPS, thermal, or cloud capabilities.

### Why FastAPI?

FastAPI provides the local HTTP application, JSON APIs, multipart upload handling, page routes, and health endpoint in the same Python stack as the existing services.

### Why SQLite?

SQLite is simple and local, so a fresh presenter can initialize the database without a separate service. It is appropriate for this single-machine prototype, not a claim about production-scale persistence.

### Why YOLO?

The repository already contains a trained custom YOLO model and an existing OpenCV/Ultralytics integration. Keeping YOLO preserves the trained artifact and avoids replacing a working detection system.

### Why A*?

A* is used for grid-based movement paths inside the image simulation. It is understandable, deterministic on the open demo grid, and sufficient for illustrating pathfinding without claiming geospatial autonomy.

### How does image input reach YOLO?

The browser sends a multipart file to `POST /api/simulation/run`. The endpoint saves a temporary file, the simulation engine loads it with OpenCV, and the lazy-loaded Ultralytics model runs inference on the image.

### How does a detection become a survivor?

For each class-0 detection, the endpoint derives prototype latitude/longitude values from the bounding-box center, then calls `coordinator.add_survivor`. The coordinator checks nearby duplicates and writes a `Survivor` row to SQLite.

### How does a survivor become a route target?

The endpoint reads survivor rows, prepends the simulated delivery home point, and passes the coordinates to the existing nearest-neighbor planner. The returned indices identify the route order.

### How does the simulation work?

The simulation engine detects objects, moves a simulated scout over a lawn-mower path, dispatches simulated delivery state toward targets, draws state on frames, and writes an MP4 using OpenCV. It is not a flight-control loop.

## Computer vision

### What does the model detect?

The loaded custom model exposes the `people` class. SARION treats class ID 0 as a survivor candidate for the prototype.

### What does confidence mean?

Confidence is the model's score for a predicted class and box. It is not proof that the object is a survivor or that the location is accurate.

### What is a bounding box?

A rectangular pixel region represented by left, top, right, and bottom coordinates around a predicted object.

### Why CPU inference?

The validated environment uses CPU-only Torch so the demo does not require a GPU. This improves portability at the cost of slower inference.

### What happens if there are zero detections?

The API returns zero detections and no new survivor target. The image simulation can still produce an output video, but there is no survivor route target from that image.

## Backend

### What happens when `/api/simulation/run` is called?

The endpoint saves the upload temporarily, runs the simulation engine, persists class-0 detections, reads survivor rows, calculates the route, returns metadata and output URLs, and removes the temporary input file.

### How is uploaded data processed?

The upload is written under the application static simulation directory with a temporary UUID filename. OpenCV reads it; generated result files remain available through static URLs.

### How is the annotated image generated?

Ultralytics renders `results[0].plot()`, and OpenCV writes the annotated image in the job output directory.

### How are results returned?

JSON contains a job ID, survivor count, detection list, image dimensions, annotated image URL, video URL, and route indices.

## Path planning

### Explain A*.

A* explores grid nodes using accumulated path cost plus a heuristic estimate to the goal. The implementation supports eight neighboring directions and skips obstacle cells. In the standard demo grid, the map is open.

### What is the heuristic?

The implementation uses Euclidean distance between the current grid position and the goal.

### What does `[0,1]` represent?

For a fresh database with one survivor, index `0` is the simulated delivery home point and index `1` is the single survivor target. With persisted records, the route can contain additional indices.

### What happens if a route cannot be found?

The A* function returns `None` for invalid or blocked endpoints. The normal prototype demo uses an open grid, so route failure is not the expected path.

## Database

### What is stored?

Survivor ID, prototype latitude, prototype longitude, confidence, status, detection timestamp, and optional image path. Mission logs store timestamp, level, message, and optional drone ID.

### Why SQLite?

It minimizes setup and is sufficient for local demonstration and interview discussion.

### How would you scale this?

A future system could move to PostgreSQL, add a message broker for mission/telemetry events, use object storage for media, and separate services by operational boundary. That is future architecture, not the current implementation.

## Simulation

### What is real?

YOLO inference, API processing, SQLite writes, route calculation, dashboard rendering, and output file creation are real software operations.

### What is simulated?

Drone movement, telemetry, GPS-like coordinates, fleet coordination, delivery, and mission execution are simulated.

### Why simulation?

The repository has no verified physical drone or flight-controller integration. Simulation makes the path reproducible and safe to demonstrate offline.

## Production

### How would you redesign this for 1,000 real drones?

I would not scale the current process directly. A future design would use edge inference where appropriate, a production database, a telemetry/message-broker layer, mission scheduling services, authenticated operator APIs, object storage, observability, fleet partitioning, safety controls, hardware adapters, and staged field validation. The current prototype should remain explicitly separate from that production architecture.
