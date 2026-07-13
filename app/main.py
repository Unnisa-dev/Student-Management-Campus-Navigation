from fastapi import FastAPI

from app.routes import students
from app.routes import navigator
from app.routes import auth

app = FastAPI(
    title="Student Campus API",
    version="1.0.0",
    description="Backend API for Student Management and Campus Navigation"
)

app.include_router(students.router)
app.include_router(navigator.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return {"message": "Student Campus API Running"}


@app.get("/health", summary="Health Check", description="Checks the health of the API.")
def health_check():
    return {"status": "healthy"}