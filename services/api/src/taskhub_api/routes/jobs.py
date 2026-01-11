from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid

router = APIRouter()
JOBS: dict[str, dict] = {}

class JobCreate(BaseModel):
    payload: dict

@router.post("")
def create_job(req: JobCreate):
    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"id": job_id, "status": "queued", "payload": req.payload}
    return {"id": job_id}

@router.get("/{job_id}")
def get_job(job_id: str):
    job = JOBS.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="job not found")
    return job
