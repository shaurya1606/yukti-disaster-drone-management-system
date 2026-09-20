# SARION Demo Script

Target duration: 5-7 minutes.

Classification: `SIMULATED / OFFLINE PROTOTYPE`

## Opening - 30 seconds

**Show:** The SARION dashboard launcher.

**Say:** "SARION is a local disaster-response research prototype. It combines real image inference and route planning with a software-only drone mission simulation. This demonstration does not connect to physical drone hardware."

## System architecture - 60 seconds

**Show:** The dashboard status and architecture document.

```text
Image -> YOLO -> Survivor -> SQLite -> Route -> Drone Simulation -> Dashboard
```

**Say:** "The image enters the existing FastAPI endpoint. Ultralytics runs `best.pt` on CPU, detections are stored as survivor records, a route is calculated, and the simulated mission produces dashboard state and a video artifact."

## Live detection - 90 seconds

**Show:** `demo\images\sarion_demo.jpg`, then the Detection panel.

1. Select the project-owned demo image.
2. Click **Run YOLO detection**.
3. Show the annotated image.
4. Point to the detection count and confidence.
5. Point to the Survivor target panel.

**Say:** "This is real inference from the trained `people` model. Each box is a model result with a confidence value. The coordinates shown later are generated for the offline prototype rather than read from GPS."

## Mission flow - 90 seconds

**Show:** Target marker, route value, and mission panel.

1. Point to the survivor marker.
2. Explain the home point and target order.
3. Point to the generated route.
4. Click **Deploy simulated delivery**.
5. Show the activity log.

**Say:** "The route is an ordered list through the home point and detected targets. The coordinator then updates simulated delivery state. No flight controller or aircraft is involved."

## Dashboard - 60 seconds

**Show:** The complete dashboard.

- Backend and database status
- Model weights/runtime status
- Scout and delivery cards
- Survivor target list
- Leaflet map
- Route and mission status
- Simulation video link

**Say:** "The dashboard is a visualization and control surface for the local prototype. Backend, database, YOLO inference, and route calculations are real software components; drone movement, telemetry, locations, coordination, and delivery are simulated."

## Limitations - 30 seconds

**Say:** "This is an offline simulated prototype. Physical drone control, real GPS telemetry, thermal fusion, cloud deployment, and autonomous flight are not implemented in this version."

## Commands

```powershell
.\venv-yolo\Scripts\python.exe scripts\showcase_demo.py
```

Dashboard: `http://127.0.0.1:8000/dashboard`
