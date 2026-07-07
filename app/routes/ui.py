from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import date

from app.database import get_db
from app.models.user import User
from app.models.application import JobApplication
from app.hash import verify_password
from app.schemas import application

router = APIRouter(prefix="/ui", tags=["ui"])
templates = Jinja2Templates(directory="app/templates")

@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/login", response_class=HTMLResponse)
def login_submit(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.password):
        return HTMLResponse("invalid Credentials",status_code=401)

    applications = (db.query(JobApplication).filter(JobApplication.user_id == user.id).all())

    return templates.TemplateResponse("dashboard.html", {"request": request, "applications": applications, "user": user})

@router.post("/create", response_class=HTMLResponse)
def create_application_ui(
        request: Request,
        company: str = Form(...),
        role: str = Form(...),
        status: str = Form(...),
        date_applied: date = Form(...),
        notes: str = Form(""),
        email: str = Form(...),
        db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == email).first()

    new_application = JobApplication(
        company=company,
        role=role,
        status=status,
        date_applied=date_applied,
        notes=notes,
        user_id = user.id
    )

    db.add(new_application)
    db.commit()

    applications  = (
        db.query(JobApplication)
        .filter(JobApplication.user_id == user.id)
        .all()
    )

    return templates.TemplateResponse("dashboard.html", {"request": request, "applications": applications, "user": user})

@router.post("/delete/{application_id}", response_class=HTMLResponse)
def delete_application_ui(
        application_id: int,
        request: Request,
        db: Session = Depends(get_db),
):
    application = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id)
        .first()
    )

    user = db.query(User).filter(User.id == application.user_id).first()

    db.delete(application)
    db.commit()

    applications = (
        db.query(JobApplication)
        .filter(JobApplication.user_id == user.id)
        .all()
    )

    return templates.TemplateResponse(
        "dashboard.html", {"request": request, "applications": applications, "user": user}
    )

@router.get("/edit/{application_id}", response_class=HTMLResponse)
def edit_page(
        application_id: int,
        request: Request,
        db: Session = Depends(get_db),
):
    application = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id)
        .first()
    )

    return templates.TemplateResponse("edit.html", {"request": request, "application": application})

@router.post("/edit/{application_id}", response_class=HTMLResponse)
def update_application_ui(
        application_id: int,
        request: Request,
        company: str = Form(...),
        role: str = Form(...),
        status: str = Form(...),
        date_applied: date = Form(...),
        notes: str = Form(""),
        db: Session = Depends(get_db),
):
    application = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id)
        .first()
    )

    application.company = company
    application.role = role
    application.status = status
    application.date_applied = date_applied
    application.notes = notes


    db.commit()

    user = db.query(User).filter(User.id == application.user_id).first()

    applications = (
        db.query(JobApplication)
        .filter(JobApplication.user_id == user.id)
        .all()
    )

    return templates.TemplateResponse(
        "dashboard.html", {"request": request, "applications": applications, "user": user}
    )