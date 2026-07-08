from fastapi import FastAPI

from api.employee_api import router as employee_router
from config import APPLICATION_NAME


app = FastAPI(
    title=APPLICATION_NAME,
    description="Employee Management REST API using FastAPI and MySQL",
    version="1.0.0",
)

app.include_router(employee_router)


@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to Employee Management API",
    }