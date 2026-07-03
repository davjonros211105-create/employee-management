import csv

from mysql.connector import Error, IntegrityError

from config import EXPORT_DIR, EXPORT_FILE
from database.db_connection import DatabaseConnection
from models.employee import Employee
from utils.exceptions import (
    DatabaseQueryError,
    DuplicateEmployeeError,
    EmployeeNotFoundError,
)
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
        self.connection = DatabaseConnection.get_connection()
        self.logger = setup_logger()

    def _row_to_employee(self, row):
        return Employee(
            row["employee_id"],
            row["employee_name"],
            row["email"],
            row["department"],
            float(row["salary"]),
            row.get("created_at"),
        )

    def add_employee(self, employee_id, name, email, department, salary):
        query = """
            INSERT INTO employees
            (employee_id, employee_name, email, department, salary)
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            validate_employee_id(employee_id),
            validate_name(name),
            validate_email(email),
            validate_department(department),
            validate_salary(salary),
        )

        try:
            cursor = self.connection.cursor()
            cursor.execute(query, values)
            self.connection.commit()
            cursor.close()
            self.logger.info("Employee Added")
            return True

        except IntegrityError as error:
            raise DuplicateEmployeeError("Employee ID or email already exists.") from error
        except Error as error:
            raise DatabaseQueryError("Unable to add employee.") from error

    def get_all_employees(self):
        query = "SELECT * FROM employees"

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query)
            rows = cursor.fetchall()
            cursor.close()
            return [self._row_to_employee(row) for row in rows]

        except Error as error:
            raise DatabaseQueryError("Unable to fetch employees.") from error

    def get_employee_by_id(self, employee_id):
        query = "SELECT * FROM employees WHERE employee_id = %s"

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, (validate_employee_id(employee_id),))
            row = cursor.fetchone()
            cursor.close()

            if not row:
                raise EmployeeNotFoundError("Employee not found.")

            return self._row_to_employee(row)

        except EmployeeNotFoundError:
            raise
        except Error as error:
            raise DatabaseQueryError("Unable to search employee.") from error

    def search_by_name(self, name):
        query = "SELECT * FROM employees WHERE employee_name LIKE %s"

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, (f"%{name.strip()}%",))
            rows = cursor.fetchall()
            cursor.close()
            self.logger.info("Search Performed")
            return [self._row_to_employee(row) for row in rows]

        except Error as error:
            raise DatabaseQueryError("Unable to search employees by name.") from error

    def search_by_email(self, email):
        query = "SELECT * FROM employees WHERE email = %s"

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, (validate_email(email),))
            row = cursor.fetchone()
            cursor.close()
            self.logger.info("Search Performed")
            return self._row_to_employee(row) if row else None

        except Error as error:
            raise DatabaseQueryError("Unable to search employee by email.") from error

    def search_by_department(self, department):
        query = "SELECT * FROM employees WHERE department = %s"

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, (validate_department(department),))
            rows = cursor.fetchall()
            cursor.close()
            self.logger.info("Search Performed")
            return [self._row_to_employee(row) for row in rows]

        except Error as error:
            raise DatabaseQueryError("Unable to search employees by department.") from error

    def update_employee(self, employee_id, name, email, department, salary):
        self.get_employee_by_id(employee_id)

        query = """
            UPDATE employees
            SET employee_name = %s,
                email = %s,
                department = %s,
                salary = %s
            WHERE employee_id = %s
        """

        values = (
            validate_name(name),
            validate_email(email),
            validate_department(department),
            validate_salary(salary),
            validate_employee_id(employee_id),
        )

        try:
            cursor = self.connection.cursor()
            cursor.execute(query, values)
            self.connection.commit()
            cursor.close()
            self.logger.info("Employee Updated")
            return True

        except IntegrityError as error:
            raise DuplicateEmployeeError("Email already exists.") from error
        except Error as error:
            raise DatabaseQueryError("Unable to update employee.") from error

    def delete_employee(self, employee_id):
        self.get_employee_by_id(employee_id)

        query = "DELETE FROM employees WHERE employee_id = %s"

        try:
            cursor = self.connection.cursor()
            cursor.execute(query, (validate_employee_id(employee_id),))
            self.connection.commit()
            cursor.close()
            self.logger.info("Employee Deleted")
            return True

        except Error as error:
            raise DatabaseQueryError("Unable to delete employee.") from error

    def sort_by_salary(self, descending=False):
        order = "DESC" if descending else "ASC"
        query = f"SELECT * FROM employees ORDER BY salary {order}"

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query)
            rows = cursor.fetchall()
            cursor.close()
            return [self._row_to_employee(row) for row in rows]

        except Error as error:
            raise DatabaseQueryError("Unable to sort employees.") from error

    def group_by_department(self):
        employees = self.get_all_employees()
        departments = {}

        for employee in employees:
            departments.setdefault(employee.department, []).append(employee)

        return departments

    def get_dashboard_statistics(self):
        try:
            cursor = self.connection.cursor(dictionary=True)

            cursor.execute("""
                SELECT
                    COUNT(*) AS total_employees,
                    COALESCE(SUM(salary), 0) AS total_salary_expense,
                    COALESCE(MAX(salary), 0) AS highest_salary,
                    COALESCE(MIN(salary), 0) AS lowest_salary,
                    COALESCE(AVG(salary), 0) AS average_salary
                FROM employees
            """)
            stats = cursor.fetchone()

            cursor.execute("""
                SELECT department, COUNT(*) AS employee_count
                FROM employees
                GROUP BY department
            """)
            department_rows = cursor.fetchall()
            cursor.close()

            stats["employees_per_department"] = {
                row["department"]: row["employee_count"]
                for row in department_rows
            }

            return stats

        except Error as error:
            raise DatabaseQueryError("Unable to generate dashboard.") from error

    def export_to_csv(self):
        EXPORT_DIR.mkdir(parents=True, exist_ok=True)
        employees = self.get_all_employees()

        try:
            with open(EXPORT_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "employee_id",
                    "employee_name",
                    "email",
                    "department",
                    "salary",
                    "created_at",
                ])

                for employee in employees:
                    writer.writerow([
                        employee.employee_id,
                        employee.name,
                        employee.email,
                        employee.department,
                        employee.salary,
                        employee.created_at,
                    ])

            return EXPORT_FILE

        except OSError as error:
            raise DatabaseQueryError("Unable to export employee data.") from error