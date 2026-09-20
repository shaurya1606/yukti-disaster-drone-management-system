# SARION Setup

## Supported environment

Use 64-bit Python 3.12.10. The validated ML stack is CPU-only and uses Torch 2.5.1+cpu because the newer Torch build failed Windows DLL initialization.

From the repository root (`Sarion`), run PowerShell:

```powershell
py -3.12 -m venv venv-yolo
.\venv-yolo\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r Mission-Control\requirements.txt
```

If PowerShell blocks activation, run the commands with `venv-yolo\Scripts\python.exe` directly or adjust the local execution policy for your user.

## Start SARION

```powershell
.\venv-yolo\Scripts\python.exe Mission-Control\run.py
```

Open <http://127.0.0.1:8000/>. The health endpoint is <http://127.0.0.1:8000/health>.

## Prototype demo

1. Run the deterministic real-inference demo:

```powershell
.\venv-yolo\Scripts\python.exe scripts\demo_detection.py
```

It uses the project-owned `demo\images\sarion_demo.jpg` validation fixture, loads `Mission-Control\best.pt`, writes stable outputs to `demo-output`, records survivor targets, generates a route, and creates a simulation video. The asset is copied from this repository's existing YOLO validation output; it is a local test fixture, not a real-time drone image.

The demo replaces `demo-output\detection.jpg` and `demo-output\simulation.mp4` on each run. It does not delete database records. To reset only the generated local SQLite state before a fresh presentation:

```powershell
Remove-Item Mission-Control\mission_control.db -Force -ErrorAction SilentlyContinue
```

2. Alternatively use the image simulation API:

```powershell
curl.exe -X POST http://127.0.0.1:8000/api/simulation/run -F "file=@path\to\sample.jpg" -F "single_drone_mode=true"
```

3. Use the returned `video_url` to view the generated simulation video.
4. The live camera scan requires an available webcam or configured stream source. The demo is `SIMULATED / OFFLINE PROTOTYPE`.

## Smoke test

With the environment installed, run:

```powershell
.\venv-yolo\Scripts\python.exe scripts\smoke_test.py
```

The smoke test checks CORE, ML, and SIMULATION independently, including actual model inference.

## Verified versions

- Python 3.12.10
- FastAPI 0.141.1
- Uvicorn 0.53.0
- SQLModel 0.0.42
- OpenCV 5.0.0.93
- NumPy 2.5.2
- Torch 2.5.1+cpu
- Ultralytics 8.4.156

## Five-minute showcase

Follow [SHOWCASE.md](SHOWCASE.md) for the presenter sequence and concise technical talking points.
