from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.deps import get_db, get_current_user
from app.models.job import Job
from app.schemas.job import JobCreate, JobResponse
from app.core.redis_client import redis_client

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/dashboard")
def dashboard(request: Request, db: Session = Depends(get_db)):
    jobs = db.query(Job).all()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"jobs": jobs}
    )


#Create job (AUTH PROTECTED)
@router.post("/jobs", response_model=JobResponse)
def create_job(
    job: JobCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    new_job = Job(
        prompt=job.prompt,
        status="pending"
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    # Push job ID to Redis queue
    redis_client.lpush("job_queue", new_job.id)

    return new_job


#Get job (AUTH PROTECTED)
@router.get("/jobs/{job_id}", response_model=JobResponse)
def get_job(
    job_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    job = db.query(Job).filter(Job.id == job_id).first()
    return job