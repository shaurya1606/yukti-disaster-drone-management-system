from fastapi import APIRouter, UploadFile, File, HTTPException, Form, Depends
from sqlmodel import Session, select
from app.services.simulation.engine import simulation_engine
from app.core.database import get_session
from app.core.config import settings
from app.models.models import Survivor
from app.services.mission.coordinator import coordinator
from app.services.planner import solve_tsp
import shutil
import os
import uuid

router = APIRouter()

@router.post("/run")
def run_simulation_endpoint(
    file: UploadFile = File(...),
    single_drone_mode: bool = Form(False),
    session: Session = Depends(get_session),
):
    # Save temp file
    file_ext = file.filename.split('.')[-1]
    temp_filename = f"temp_{uuid.uuid4()}.{file_ext}"
    temp_path = os.path.join(simulation_engine.upload_dir, temp_filename)
    
    # Ensure dir exists
    os.makedirs(simulation_engine.upload_dir, exist_ok=True)
    
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        result = simulation_engine.run_simulation(temp_path, single_drone_mode=single_drone_mode)
        width = result["image_size"]["width"]
        height = result["image_size"]["height"]
        for detection in result["detections"]:
            if detection["class_id"] != 0:
                continue
            x1, y1, x2, y2 = detection["box"]
            lat = settings.DEFAULT_LAT + (((x1 + x2) / 2) / width - 0.5) * 0.0001
            lon = settings.DEFAULT_LON + (((y1 + y2) / 2) / height - 0.5) * 0.0001
            coordinator.add_survivor(lat, lon, detection["confidence"])

        survivors = session.exec(select(Survivor)).all()
        points = [(coordinator.delivery.telemetry.lat, coordinator.delivery.telemetry.lon)]
        points.extend((survivor.lat, survivor.lon) for survivor in survivors)
        result["route"] = solve_tsp(points, start_index=0) if len(points) > 1 else [0]
        return result
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Clean up input image if needed, or keep it for reference
        # For now we keep it or maybe delete it. Let's delete to save space.
        if os.path.exists(temp_path):
            os.remove(temp_path)
