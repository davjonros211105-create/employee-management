import re

from config import DEFAULT_DEPARTMENT
from utils.exceptions import ValidationError

EMAIL_PATTERN = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"


def validate_employee_id(employee_id):
    employee_id = str(employee_id).strip()
    if not employee_id:
        raise ValidationError("Employee ID cannot be empty.")
    return employee_id


def validate_name(name):
    name = str(name).strip()
    if not name:
        raise ValidationError("Name cannot be empty.")
    if len(name) < 2:
        raise ValidationError("Name must contain at least 2 characters.")
    return name


def validate_email(email):
    email = str(email).strip()
    if not re.match(EMAIL_PATTERN, email):
        raise ValidationError("Invalid email address.")
    return email


def validate_department(department):
    department = str(department).strip()
    return department if department else DEFAULT_DEPARTMENT


def validate_salary(salary):
    try:
        salary = float(salary)
    except ValueError:
        raise ValidationError("Salary must be a valid number.")

    if salary < 0:
        raise ValidationError("Salary cannot be negative.")

    return salary