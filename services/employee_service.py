import csv
import json
from json import JSONDecodeError

from config import DATA_DIR, EMPLOYEE_DATA_FILE, EXPORT_DIR, EXPORT_FILE
from models.employee import Employee
from utils.exceptions import EmployeeNotFoundError, StorageError, ValidationError
from utils.logger import setup_logger
from utils.validators import (
    validate_department,
    validate_email,
    validate_employee_id,
    validate_name,
    validate_salary,
)


class EmployeeService:
    def __init__(self):
        self.logger = setup_logger()
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        EXPORT_DIR.mkdir(parents=True, exist_ok=True)
        self.employees = self._load_employees()

    def _load_employees(self):
        if not EMPLOYEE_DATA_FILE.exists():
            self._save_raw_data([])
            return []

        try:
            with open(EMPLOYEE_DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
        except JSONDecodeError:
            self.logger.error("Missing or corrupted employees.json")
            self._save_raw_data([])
            return []
        except OSError as error:
            raise StorageError("Unable to read employee data.") from error

        if not isinstance(data, list):
            self._save_raw_data([])
            return []

        employees = []
        for item in data:
            try:
                employees.append(Employee.from_dict(item))
            except (KeyError, TypeError):
                self.logger.warning("Skipped invalid employee record")

        return employees

    def _save_raw_data(self, data):
        with open(EMPLOYEE_DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def _save_employees(self):
        try:
            self._save_raw_data([employee.to_dict() for employee in self.employees])
        except OSError as error:
            raise StorageError("Unable to save employee data.") from error

    def add_employee(self, employee_id, name, email, department, salary):
        employee = Employee(
            validate_employee_id(employee_id),
            validate_name(name),
            validate_email(email),
            validate_department(department),
            validate_salary(salary),
        )

        if self.get_employee_by_id(employee.employee_id, raise_error=False):
            raise ValidationError("Employee ID already exists.")

        self.employees.append(employee)
        self._save_employees()
        self.logger.info("Employee Added")
        return employee

    def get_employee_by_id(self, employee_id, raise_error=True):
        employee_id = validate_employee_id(employee_id)

        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee

        if raise_error:
            raise EmployeeNotFoundError("Employee not found.")

        return None

    def get_all_employees(self):
        return self.employees

    def update_employee(self, employee_id, name=None, email=None, department=None, salary=None):
        employee = self.get_employee_by_id(employee_id)

        if name:
            employee.name = validate_name(name)
        if email:
            employee.email = validate_email(email)
        if department:
            employee.department = validate_department(department)
        if salary:
            employee.salary = validate_salary(salary)

        self._save_employees()
        self.logger.info("Employee Updated")
        return employee

    def delete_employee(self, employee_id):
        employee = self.get_employee_by_id(employee_id)
        self.employees.remove(employee)
        self._save_employees()
        self.logger.info("Employee Deleted")
        return employee

    def search_by_email(self, email):
        email = email.strip().lower()
        self.logger.info("Search Performed")

        for employee in self.employees:
            if employee.email.lower() == email:
                return employee

        return None

    def search_by_name(self, name):
        name = name.strip().lower()
        self.logger.info("Search Performed")
        return [employee for employee in self.employees if name in employee.name.lower()]

    def search_by_department(self, department):
        department = department.strip().lower()
        self.logger.info("Search Performed")
        return [
            employee
            for employee in self.employees
            if employee.department.lower() == department
        ]

    def filter_by_salary_range(self, minimum_salary, maximum_salary):
        minimum_salary = validate_salary(minimum_salary)
        maximum_salary = validate_salary(maximum_salary)

        if minimum_salary > maximum_salary:
            raise ValidationError("Minimum salary cannot be greater than maximum salary.")

        self.logger.info("Search Performed")
        return [
            employee
            for employee in self.employees
            if minimum_salary <= employee.salary <= maximum_salary
        ]

    def sort_employees(self, sort_by, descending=False):
        fields = {
            "id": "employee_id",
            "name": "name",
            "salary": "salary",
        }

        if sort_by not in fields:
            raise ValidationError("Invalid sorting option.")

        return sorted(
            self.employees,
            key=lambda employee: getattr(employee, fields[sort_by]),
            reverse=descending,
        )

    def group_by_department(self):
        departments = {}

        for employee in self.employees:
            departments.setdefault(employee.department, []).append(employee)

        return departments

    def get_dashboard_statistics(self):
        salaries = [employee.salary for employee in self.employees]

        if not salaries:
            return {
                "total_employees": 0,
                "total_salary_expense": 0,
                "highest_salary": 0,
                "lowest_salary": 0,
                "average_salary": 0,
                "employees_per_department": {},
            }

        return {
            "total_employees": len(self.employees),
            "total_salary_expense": sum(salaries),
            "highest_salary": max(salaries),
            "lowest_salary": min(salaries),
            "average_salary": sum(salaries) / len(salaries),
            "employees_per_department": {
                department: len(employees)
                for department, employees in self.group_by_department().items()
            },
        }

    def export_to_csv(self):
        EXPORT_DIR.mkdir(parents=True, exist_ok=True)

        with open(EXPORT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["employee_id", "name", "email", "department", "salary"],
            )
            writer.writeheader()

            for employee in self.employees:
                writer.writerow(employee.to_dict())

        return EXPORT_FILE