"""Start SARION and open the showcase dashboard."""

import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / "venv-yolo" / "Scripts" / "python.exe"
MODEL = ROOT / "Mission-Control" / "best.pt"
DEMO_INPUT = ROOT / "demo" / "images" / "sarion_demo.jpg"
URL = "http://127.0.0.1:8000/dashboard"


def main() -> int:
    if not PYTHON.is_file():
        raise SystemExit("venv-yolo is missing. Follow SETUP.md first.")
    if not MODEL.is_file():
        raise SystemExit(f"Model not found: {MODEL}")
    if not DEMO_INPUT.is_file():
        raise SystemExit(f"Demo input not found: {DEMO_INPUT}")
    process = subprocess.Popen([str(PYTHON), "Mission-Control/run.py"], cwd=ROOT)
    try:
        for _ in range(30):
            try:
                with urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=1) as response:
                    if response.status == 200:
                        subprocess.run([str(PYTHON), "scripts/demo_detection.py", "--input", str(DEMO_INPUT)], cwd=ROOT, check=True)
                        print("SARION is online")
                        print(f"Opening {URL}")
                        webbrowser.open(URL)
                        print("Press Ctrl+C to stop the showcase server.")
                        process.wait()
                        return process.returncode or 0
            except OSError:
                time.sleep(1)
        process.terminate()
        raise SystemExit("SARION did not become healthy within 30 seconds.")
    except KeyboardInterrupt:
        process.terminate()
        return 0


if __name__ == "__main__":
    sys.exit(main())
