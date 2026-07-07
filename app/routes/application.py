from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.application import JobApplication
from app.schemas.application import ApplicationCreate, ApplicationOut, ApplicationUpdate
from app.dependencies import get_current_user
from app.models.user import User




router = APIRouter(prefix="/applications", tags=["applications"])



@router.get("/", response_model=list[ApplicationOut])
def get_applications(db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    applications = (
        db.query(JobApplication)
        .filter(JobApplication.user_id == current_user.id)
        .all()
    )
    return applications

@router.post("/", response_model=ApplicationOut)
def create_application(
    application: ApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)

):
    new_application = JobApplication(
        company=application.company,
        role=application.role,
        status=application.status,
        date_applied=application.date_applied,
        notes=application.notes,
        user_id=current_user.id
    )
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    return new_application

@router.get("/{application_id}", response_model=ApplicationOut)
def get_application(application_id: int, db: Session = Depends(get_db)):
    application = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id)
        .first()
    )

    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")

    return application


@router.put("/{application_id}", response_model=ApplicationOut)
def update_application(
        application_id: int,
        application_update: ApplicationUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    application = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id, JobApplication.user_id == current_user.id)
        .first()
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    update_data = application_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(application, key, value)

    db.commit()
    db.refresh(application)
    return application

@router.delete("/delete-test/{application_id}", status_code=200, response_model=dict , summary="Delete a job application")
def delete_application(
        application_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    application = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id, JobApplication.user_id == current_user.id)
        .first()
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )
    db.delete(application)
    db.commit()

    return {"message": "Application deleted successfully"}


