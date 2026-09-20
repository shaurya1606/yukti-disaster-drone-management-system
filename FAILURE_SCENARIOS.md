# SARION Failure Scenarios

This document describes the current prototype honestly. It does not imply production-grade recovery behavior.

## Model unavailable

### Current prototype behavior
Core application routes can start because the model is loaded lazily. An inference request fails with an HTTP 500 and the underlying error is logged/returned as detail.

### What the user sees
The dashboard can load, but detection does not complete and the result summary reports the request failure. `/health` reports whether the model weights are present and whether the runtime has loaded the model.

### How to explain it
"The web shell is independent from inference startup, but this demonstration requires a working Torch/Ultralytics environment and `best.pt`."

### Production improvement
Add explicit readiness checks, model process supervision, fallback behavior, alerting, and an operator-facing error model.

## Invalid image

### Current prototype behavior
OpenCV cannot read the input and the request returns HTTP 500 with an error detail such as `Could not load image`.

### What the user sees
The detection action does not produce an annotated result.

### How to explain it
"The demo expects a readable image file such as the documented JPG fixture."

### Production improvement
Validate MIME type, size, dimensions, encoding, and upload content before inference.

## No survivor detected

### Current prototype behavior
The inference response contains zero class-0 survivor candidates. No new survivor record is created for that image.

### What the user sees
The detection count is zero and there is no new target to route to.

### How to explain it
"Zero detections is a valid model result, not a fabricated success."

### Production improvement
Add calibrated thresholds, review workflows, confidence reporting, and more representative validation data.

## Database unavailable

### Current prototype behavior
Startup table creation or a database operation raises an error. Status/log/survivor operations cannot complete.

### What the user sees
The server may fail startup or the affected API returns an error.

### How to explain it
"SQLite is a local file dependency for this prototype; it is not a highly available database service."

### Production improvement
Use managed persistence, migrations, backups, health checks, retries, and concurrency testing.

## Simulation failure

### Current prototype behavior
An inference, frame-generation, or video-writer exception causes the API request to return HTTP 500. The server logs the traceback.

### What the user sees
No usable result link is returned.

### How to explain it
"The simulation depends on local OpenCV codecs and CPU resources. The verified machine uses the `mp4v` fallback when OpenH264 is unavailable."

### Production improvement
Use robust media encoding, bounded jobs, cleanup policies, job status, and artifact validation.

## Camera unavailable

### Current prototype behavior
The live camera streamer cannot read frames and does not provide live detections. The offline upload/demo path remains the recommended presentation path.

### What the user sees
The dashboard can load, but the live feed remains idle/unavailable.

### How to explain it
"A camera is optional for the showcase; the verified demo uses a project-owned image."

### Production improvement
Add device discovery, reconnect policy, stream health, and operator controls.

## GPU unavailable

### Current prototype behavior
The validated environment runs CPU inference. CUDA is not required.

### What the user sees
The demo completes, with longer inference time than a suitable GPU setup.

### How to explain it
"CPU was chosen to make this student prototype reproducible on ordinary hardware."

### Production improvement
Profile CPU/GPU/edge options and make device selection explicit and observable.

## Network unavailable

### Current prototype behavior
The local backend and local model can work without network access after dependencies and assets are installed. External CDN assets used by the existing browser pages, such as Leaflet/Tailwind/Lucide, may not load offline.

### What the user sees
The dashboard API may work while map tiles or browser styling/icons are incomplete if external assets are unreachable.

### How to explain it
"The application logic is local, but some existing presentation assets are loaded from public CDNs."

### Production improvement
Bundle or self-host frontend assets and add offline checks for all presentation dependencies.
