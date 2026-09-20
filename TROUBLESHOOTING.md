# SARION Troubleshooting

## `No module named uvicorn`

Use the validated ML environment explicitly:

```powershell
.\venv-yolo\Scripts\python.exe -m pip install -r Mission-Control\requirements.txt
.\venv-yolo\Scripts\python.exe Mission-Control\run.py
```

## Torch DLL error on Windows

The original Python 3.14 environment and Torch 2.14.0 failed with `WinError 1114`. The CPU Torch 2.14.0 wheel also failed. The verified fix is 64-bit Python 3.12.10 with `torch==2.5.1+cpu` and `torchvision==0.20.1+cpu` in `venv-yolo`. Do not delete the model weights.

## Missing `best.pt`

The Mission-Control model path is `Mission-Control\best.pt`. The application can serve its landing page, health endpoint, and status API without loading the model, but image and camera detection require the weights.

## Camera unavailable

The dashboard can load without a camera. Start a scan only after connecting a webcam or configuring a stream source in the application settings. The image simulation endpoint is the preferred camera-independent demo.

## Port 8000 is busy

Stop the process using port 8000 or run Uvicorn manually on another port:

```powershell
.\venv-yolo\Scripts\python.exe -m uvicorn app.main:app --app-dir Mission-Control --host 127.0.0.1 --port 8001
```

## Database

SQLite is created at `Mission-Control\mission_control.db` on first startup. Stop the app before removing it during a local reset.

For a clean presentation state, remove only that generated database and rerun the server:

```powershell
Remove-Item Mission-Control\mission_control.db -Force -ErrorAction SilentlyContinue
```
