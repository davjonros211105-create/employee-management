from fastapi import APIRouter, HTTPException, Query, status
from pydantic import BaseModel, Field

from services.employee_service import EmployeeService
from utils.exceptions import (
    DatabaseConnectionError,
    DatabaseQueryError,
    DuplicateEmployeeError,
    EmployeeNotFoundError,
    ValidationError,
)


router = APIRouter(prefix="/employees", tags=["Employees"])
employee_service = EmployeeService()


class EmployeeRequest(BaseModel):
    employee_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=5)
    department: str = Field(..., min_length=1)
    salary: float = Field(..., ge=0)


class EmployeeUpdateRequest(BaseModel):
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=5)
    department: str = Field(..., min_length=1)
    salary: float = Field(..., ge=0)


def success_response(message, data=None):
    return {
        "success": True,
        "message": message,
        "data": data,
    }


def error_response(message, status_code):
    raise HTTPException(
        status_code=status_code,
        detail={
            "success": False,
            "message": message,
        },
    )


def handle_api_error(error):
    if isinstance(error, EmployeeNotFoundError):
        error_response(str(error), status.HTTP_404_NOT_FOUND)

    if isinstance(error, DuplicateEmployeeError):
        error_response(str(error), status.HTTP_409_CONFLICT)

    if isinstance(error, ValidationError):
        error_response(str(error), status.HTTP_400_BAD_REQUEST)

    if isinstance(error, (DatabaseConnectionError, DatabaseQueryError)):
        error_response(str(error), status.HTTP_500_INTERNAL_SERVER_ERROR)

    error_response("Something went wrong.", status.HTTP_500_INTERNAL_SERVER_ERROR)


@router.get("")
def get_employees(
    department: str | None = None,
    min_salary: float | None = Query(None, ge=0),
    max_salary: float | None = Query(None, ge=0),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    sort_by: str = Query("employee_id"),
    order: str = Query("asc"),
):
    try:
        employees = employee_service.get_employees(
            department=department,
            min_salary=min_salary,
            max_salary=max_salary,
            page=page,
            size=size,
            sort_by=sort_by,
            order=order,
        )

        return success_response(
            "Employees fetched successfully",
            [employee.__dict__ for employee in employees],
        )

    except Exception as error:
        handle_api_error(error)


@router.get("/{employee_id}")
def get_employee_by_id(employee_id: str):
    try:
        employee = employee_service.get_employee_by_id(employee_id)

        return success_response(
            "Employee fetched successfully",
            employee.__dict__,
        )

    except Exception as error:
        handle_api_error(error)


@router.post("", status_code=status.HTTP_201_CREATED)
def add_employee(employee: EmployeeRequest):
    try:
        employee_service.add_employee(
            employee.employee_id,
            employee.name,
            employee.email,
            employee.department,
            employee.salary,
        )

        return success_response("Employee added successfully")

    except Exception as error:
        handle_api_error(error)


@router.put("/{employee_id}")
def update_employee(employee_id: str, employee: EmployeeUpdateRequest):
    try:
        employee_service.update_employee(
            employee_id,
            employee.name,
            employee.email,
            employee.department,
            employee.salary,
        )

        return success_response("Employee updated successfully")

    except Exception as error:
        handle_api_error(error)


@router.delete("/{employee_id}")
def delete_employee(employee_id: str):
    try:
        employee_service.delete_employee(employee_id)

        return success_response("Employee deleted successfully")

    except Exception as error:
        handle_api_error(error)