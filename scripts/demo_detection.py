"""Run the real SARION YOLO and offline mission simulation demo."""

import argparse
import shutil
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
APP_ROOT = REPO_ROOT / "Mission-Control"
sys.path.insert(0, str(APP_ROOT))

import cv2  # noqa: E402
from ultralytics import YOLO  # noqa: E402

from app.core.config import settings  # noqa: E402
from app.core.database import create_db_and_tables  # noqa: E402
from app.services.mission.coordinator import coordinator  # noqa: E402
from app.services.planner import solve_tsp  # noqa: E402
from app.services.simulation.engine import simulation_engine  # noqa: E402


def default_input() -> Path:
    return REPO_ROOT / "demo" / "images" / "sarion_demo.jpg"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the SARION offline YOLO demo")
    parser.add_argument("--input", type=Path, default=default_input())
    args = parser.parse_args()
    input_path = args.input.resolve()
    if not input_path.is_file():
        raise SystemExit(f"Input image not found: {input_path}")
    if not Path(settings.MODEL_PATH).is_file():
        raise SystemExit(f"Model not found: {settings.MODEL_PATH}")

    create_db_and_tables()
    model = YOLO(settings.MODEL_PATH)
    results = model(str(input_path), verbose=False)
    result = results[0]
    detections = []
    image = cv2.imread(str(input_path))
    height, width = image.shape[:2]
    for box in result.boxes:
        confidence = float(box.conf[0])
        class_id = int(box.cls[0])
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        detections.append({"class": result.names[class_id], "confidence": confidence, "box": [x1, y1, x2, y2]})
        if class_id == 0:
            lat = coordinator.scout.telemetry.lat + ((x1 + x2) / 2 / width - 0.5) * 0.0001
            lon = coordinator.scout.telemetry.lon + ((y1 + y2) / 2 / height - 0.5) * 0.0001
            coordinator.add_survivor(lat, lon, confidence)

    survivors = [(coordinator.delivery.telemetry.lat, coordinator.delivery.telemetry.lon)]
    survivors.extend((d["box"][1] / height, d["box"][0] / width) for d in detections if d["class"] == result.names[0])
    route = solve_tsp(survivors, start_index=0)
    output_dir = REPO_ROOT / "demo-output"
    output_dir.mkdir(exist_ok=True)
    annotated_path = output_dir / "detection.jpg"
    video_path = output_dir / "simulation.mp4"
    for output in (annotated_path, video_path):
        output.unlink(missing_ok=True)
    cv2.imwrite(str(annotated_path), result.plot())
    simulation = simulation_engine.run_simulation(str(input_path), single_drone_mode=True)
    generated_video = Path(settings.STATIC_DIR) / Path(*simulation["video_url"].lstrip("/").split("/")[1:])
    if not generated_video.is_file():
        raise RuntimeError(f"Simulation video was not created: {generated_video}")
    shutil.copy2(generated_video, video_path)
    shutil.rmtree(generated_video.parent, ignore_errors=True)

    survivor_count = sum(d["class"] == result.names[0] for d in detections)
    print("SARION SHOWCASE DEMO")
    print("====================")
    print("Environment      : OK")
    print("Model            : best.pt")
    print("Inference        : OK")
    print(f"Detections       : {len(detections)}")
    print(f"Survivors        : {survivor_count}")
    print(f"Route            : {route}")
    print("Simulation       : OK")
    print("\nOutput:")
    print(f"  Annotated image : {annotated_path}")
    print(f"  Simulation video: {video_path}")
    print("\nMode:")
    print("  SIMULATED / OFFLINE PROTOTYPE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())