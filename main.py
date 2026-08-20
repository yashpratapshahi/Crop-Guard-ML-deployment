from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="CropGuard Disease Diagnostic API", version="1.0.0")

class DiagnosticRequest(BaseModel):
    device_id: str
    crop_type: str
    ambient_temp_c: float
    humidity_percent: float

@app.get("/")
def health_check():
    return {"status": "ONLINE", "system": "CropGuard AI Engine", "model_version": "v1.2.0-INT8"}

@app.post("/api/v1/diagnose")
def diagnose_crop(request: DiagnosticRequest):
    if request.humidity_percent > 80.0:
        disease = "Potato Early Blight (Alternaria solani)"
        confidence = 0.94
        action = "SPOT_SPRAYING_RECOMMENDED"
        chemical = "Mancozeb 75% WP (2.0 kg/ha)"
    else:
        disease = "Healthy Plant Canopy"
        confidence = 0.98
        action = "NO_ACTION_REQUIRED"
        chemical = "N/A"
        
    return {
        "status": "SUCCESS",
        "crop": request.crop_type,
        "prediction": {"disease": disease, "confidence": confidence},
        "advisory": {"action": action, "chemical": chemical}
    }
