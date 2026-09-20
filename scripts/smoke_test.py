"""Run the camera-independent SARION prototype smoke checks."""

import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
APP_ROOT = REPO_ROOT / "Mission-Control"
sys.path.insert(0, str(APP_ROOT))

from fastapi.testclient import TestClient  # noqa: E402

from app.core.database import create_db_and_tables  # noqa: E402
from app.main import app  # noqa: E402
from app.services.detector import streamer  # noqa: E402
from app.services.drone.base import DroneMode  # noqa: E402
from app.services.drone.simulated import SimulatedDrone  # noqa: E402
from app.services.planner import solve_tsp  # noqa: E402


DEMO_INPUT = REPO_ROOT / "demo" / "images" / "sarion_demo.jpg"


def main() -> int:
    create_db_and_tables()
    with TestClient(app) as client:
        checks = {
            "root": client.get("/").status_code == 200,
            "health": client.get("/health").status_code == 200,
            "status": client.get("/api/status").status_code == 200,
            "logs": client.get("/api/logs").status_code == 200,
        }

    print("CORE")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")

    ml_passed = False
    try:
        import torch
        from ultralytics import YOLO

        model = YOLO(str(APP_ROOT / "best.pt"))
        result = model(str(DEMO_INPUT), verbose=False)[0]
        ml_passed = len(result.boxes) > 0
        print("ML")
        print(f"torch: PASS ({torch.__version__}, CUDA={torch.cuda.is_available()})")
        print("ultralytics: PASS")
        print("model_load: PASS")
        print(f"inference: {'PASS' if ml_passed else 'FAIL'} ({len(result.boxes)} detections)")
    except Exception as exc:
        print("ML")
        print(f"torch/ultralytics/model/inference: BLOCKED ({exc})")

    route_passed = solve_tsp([(0.0, 0.0), (1.0, 1.0), (0.5, 0.2)], start_index=0) == [0, 2, 1]
    drone = SimulatedDrone("SMOKE-01", 0.0, 0.0)
    drone.set_mode(DroneMode.SCANNING)
    drone.takeoff(10)
    simulation_passed = drone.get_telemetry().altitude == 10
    drone.running = False
    print("SIMULATION")
    print(f"route_planning: {'PASS' if route_passed else 'FAIL'}")
    print(f"drone_state: {'PASS' if simulation_passed else 'FAIL'}")

    return 0 if all(checks.values()) and route_passed and simulation_passed and ml_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
