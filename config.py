from pathlib import Path

APPLICATION_NAME = "Employee Management"
DEFAULT_DEPARTMENT = "General"

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
EXPORT_DIR = BASE_DIR / "exports"

EMPLOYEE_DATA_FILE = DATA_DIR / "employees.json"
LOG_FILE = LOG_DIR / "application.log"
EXPORT_FILE = EXPORT_DIR / "employees.csv"