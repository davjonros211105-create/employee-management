from pathlib import Path
import os


APPLICATION_NAME = "Employee Management"
DEFAULT_DEPARTMENT = "General"

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
EXPORT_DIR = BASE_DIR / "exports"

LOG_FILE = LOG_DIR / "application.log"
EXPORT_FILE = EXPORT_DIR / "employees.csv"

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "davidrose21")
DB_NAME = os.getenv("DB_NAME", "employee_management")