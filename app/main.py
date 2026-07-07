from fastapi import FastAPI
from app.database import engine
from app.models.application import JobApplication
from app.routes.application import router as application_router
from fastapi.routing import APIRoute
from app.models.user import User
from app.routes.user import router as user_router
from app.routes.auth import router as auth_router
from app.routes.ui import router as ui_router


app = FastAPI()

JobApplication.metadata.create_all(bind=engine)

app.include_router(application_router)
app.include_router(user_router)
app.include_router(auth_router)
app.include_router(ui_router)

@app.get("/")
def root():
    return {"message": "Job Application Tracker API"}


for route in app.routes:
    if isinstance(route, APIRoute):
        print(f"{route.methods} {route.path}")


