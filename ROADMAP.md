# SARION Roadmap

This roadmap separates what exists from future engineering. Nothing in the future sections is implemented by this prototype.

## Current

- Local FastAPI and Jinja dashboard
- SQLite survivor and mission-log persistence
- Ultralytics YOLO inference with `Mission-Control/best.pt`
- CPU inference in the validated Python 3.12 environment
- Project-owned offline demo image
- Survivor target creation from detections
- Nearest-neighbor target ordering
- A* pathfinding inside the image simulation
- Simulated scout and delivery drone state
- Annotated image and simulation video outputs
- Leaflet map visualization with explicitly simulated locations
- Smoke test and one-command showcase launcher

## Next

### Real drone integration preparation
- Define a hardware adapter interface and test contract.
- Add replayable telemetry fixtures before connecting hardware.
- Separate simulated coordinates from real telemetry types.

### Reliability and observability
- Add structured request and inference timing logs.
- Add focused automated API tests for upload failures and missing artifacts.
- Improve cleanup and retention policies for generated media.
- Add explicit model version metadata to demo results.

### Data and planning
- Add a clearer domain model for missions and route status.
- Introduce obstacle fixtures and route-failure tests.
- Evaluate target ordering against a true geospatial planner when requirements are known.

### Inference
- Profile CPU latency and memory usage.
- Add optional hardware-appropriate inference acceleration without making it mandatory.
- Evaluate detection confidence thresholds against a labeled validation set.

## Production

- Physical drone adapters and flight-controller safety validation
- Real GPS telemetry and coordinate quality controls
- Distributed mission coordination for large fleets
- PostgreSQL or another production database
- Redis/message broker for telemetry and mission events
- Object storage for images and videos
- Authentication, authorization, and RBAC
- Observability, audit logs, alerting, and backups
- GPU or edge inference deployment
- Thermal camera fusion
- Obstacle avoidance and geofencing backed by verified sensor data
- Cloud deployment and network-security architecture
- Safety review, field testing, and regulatory compliance

## Boundary

The current system remains a `SIMULATED / OFFLINE PROTOTYPE`. The roadmap does not change that classification.
