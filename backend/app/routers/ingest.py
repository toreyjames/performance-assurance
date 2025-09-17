from fastapi import APIRouter, UploadFile, File
import hashlib
from datetime import datetime

router = APIRouter()

@router.post("/dataset")
async def upload_dataset(file: UploadFile = File(...)):
    data = await file.read()
    h = hashlib.sha256(data).hexdigest()
    return {
        "filename": file.filename,
        "sha256": h,
        "size": len(data),
        "uploaded_at": datetime.utcnow().isoformat() + "Z"
    }

@router.get("/datasets")
async def list_datasets():
    return {"datasets": []}
