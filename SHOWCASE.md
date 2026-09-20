# SARION 5-Minute Showcase

Classification: `SIMULATED / OFFLINE PROTOTYPE`

## Before the demo

From the repository root, prepare the validated environment once:

```powershell
py -3.12 -m venv venv-yolo
.\venv-yolo\Scripts\Activate.ps1
python -m pip install -r Mission-Control\requirements.txt
```

## Presentation sequence

1. **Start SARION**
   ```powershell
   .\venv-yolo\Scripts\python.exe scripts\showcase_demo.py
   ```
   Say: "This starts the existing local FastAPI service, runs the real CPU YOLO demo, and opens the dashboard."

2. **Open the dashboard**
   Visit `http://127.0.0.1:8000/dashboard` if it does not open automatically.
   Say: "The dashboard is local, and the status cards distinguish the working backend/model from simulated mission state."

3. **Explain system status**
   Point to Backend, Database, YOLO model, and the `SIMULATED / OFFLINE PROTOTYPE` label.
   Say: "YOLO inference and SQLite are real software components; drone positions and mission execution are simulated."

4. **Upload the demo image**
   Choose `demo\images\sarion_demo.jpg` in the Detection panel.
   Say: "This is a small repository-owned validation image, so the demo does not depend on a package-internal sample path."

5. **Run YOLO detection**
   Click **Run YOLO detection**.
   Say: "The existing `best.pt` model runs on CPU. The annotated image and confidence values are returned from the real inference response."

6. **Explain detected survivors**
   Point to the detection summary and Survivor targets panel.
   Say: "Person detections become survivor records in SQLite with confidence and simulated coordinates."

7. **Show the target on the map**
   Point to the red survivor marker and the `SIMULATED LOCATION` label.
   Say: "These coordinates are generated for the prototype; they are not verified GPS telemetry."

8. **Explain the route**
   Point to the route value in Mission.
   Say: "The existing planner generates the route through the home point and detected targets."

9. **Start the simulation**
   Click **Deploy simulated delivery** after targets exist.
   Say: "This exercises the existing software drone coordinator and delivery state machine."

10. **Show the result**
    Open the generated simulation video link and point to the activity log.
    Say: "The video is an offline OpenCV simulation artifact, not a recording from a physical drone."

11. **Explain what is simulated**
    Say: "Multi-drone movement, telemetry, delivery, and locations are simulated. No physical drone control is connected."

12. **Explain future extensions**
    Say: "Future work could add verified GPS and hardware adapters, thermal input, and deployment infrastructure, but those are outside this prototype."

## Validation commands

```powershell
.\venv-yolo\Scripts\python.exe scripts\smoke_test.py
.\venv-yolo\Scripts\python.exe scripts\demo_detection.py
```
