# SARION Live Demo

Classification: `SIMULATED / OFFLINE PROTOTYPE`

## STEP 1 - Start SARION

### What I do

From the repository root, run:

```powershell
.\venv-yolo\Scripts\python.exe scripts\showcase_demo.py
```

### What I should see

The terminal reports the server is online, real inference completes, and the dashboard URL opens.

### What I should say

"This command starts the local FastAPI service, runs the real CPU YOLO demonstration, and opens the dashboard."

## STEP 2 - Open the dashboard

### What I do

Open `http://127.0.0.1:8000/dashboard` if it did not open automatically.

### What I should see

SARION response dashboard with status cards, detection, fleet, targets, map, mission, and activity sections.

### What I should say

"This is a local engineering dashboard for the offline prototype."

## STEP 3 - Show system status

### What I do

Point to Backend, Database, YOLO model, and the `SIMULATED / OFFLINE PROTOTYPE` badge.

### What I should see

Backend online, SQLite online, and model weights ready/loaded according to the current request state.

### What I should say

"The backend, database, and model are real software components. Drone state is simulated."

## STEP 4 - Upload demo image

### What I do

In **Find survivors**, choose `demo\images\sarion_demo.jpg`.

### What I should see

The input preview appears.

### What I should say

"This is the project-owned deterministic demo fixture, so the presentation does not depend on a camera or package-internal sample."

## STEP 5 - Run detection

### What I do

Click **Run YOLO detection**.

### What I should see

The state changes to complete, an annotated image appears, and the detection summary reports the actual count.

### What I should say

"The existing `best.pt` model is running real CPU inference on this image."

## STEP 6 - Explain bounding boxes and confidence

### What I do

Point to the annotated image and the detection summary.

### What I should see

A model-drawn box and confidence value for each returned detection.

### What I should say

"The box is a pixel region predicted by YOLO. Confidence is the model score for that prediction; it is not a guarantee of identity or survival status."

## STEP 7 - Show survivor record

### What I do

Point to the Survivors detected panel.

### What I should see

A survivor target with ID, confidence, prototype coordinates, and status.

### What I should say

"The detected class becomes a SQLite survivor record. The coordinates in this offline flow are generated for the prototype."

## STEP 8 - Show map

### What I do

Point to the red target marker and map legend.

### What I should see

Survivor and drone markers on the Leaflet map, labeled as simulated location.

### What I should say

"This is a visualization of simulated positions, not verified GPS telemetry."

## STEP 9 - Explain A* route

### What I do

Point to the route value in the Mission panel.

### What I should see

A route beginning at the home point, such as `[0, 1]` for a fresh one-target database.

### What I should say

"The route is a prototype ordering/path result through the home point and targets."

## STEP 10 - Run simulation

### What I do

Click **Deploy simulated delivery**.

### What I should see

Mission status and activity log update; the simulated delivery drone changes state.

### What I should say

"This invokes the existing software-only mission coordinator. It does not control a physical aircraft."

## STEP 11 - Show generated video

### What I do

Open the generated simulation video link.

### What I should see

An offline OpenCV simulation video.

### What I should say

"This video visualizes the simulated mission. It is not recorded drone footage."

## Reset between presentations

The database persists records. For a clean local presentation state, stop the server and run:

```powershell
Remove-Item Mission-Control\mission_control.db -Force -ErrorAction SilentlyContinue
```

## Honest closing

"Real software functionality includes YOLO inference, survivor persistence, route calculation, and the dashboard. Simulated functionality includes drone movement, telemetry, locations, coordination, and delivery. Physical drone control, GPS telemetry, thermal fusion, cloud deployment, and real autonomous flight are planned, not implemented."
