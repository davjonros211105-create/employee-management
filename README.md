# Employee Management API

Employee Management API is a Python project built with FastAPI and MySQL. It allows users to add, view, search, update, delete, sort, and filter employee records using REST API endpoints.

## Features

- Add employee
- View all employees
- Search employee by ID
- Search employees by department
- Search employees by salary range
- Update employee
- Delete employee
- Pagination
- Sorting
- MySQL database storage
- Standard API response format
- Swagger API documentation

## Technologies Used

- Python
- FastAPI
- Uvicorn
- MySQL
- MySQL Connector Python

## Project Structure

```text
Employee-Management/
├── api/
│   ├── __init__.py
│   └── employee_api.py
├── database/
│   ├── __init__.py
│   └── db_connection.py
├── models/
│   └── employee.py
├── services/
│   └── employee_service.py
├── utils/
│   ├── exceptions.py
│   ├── logger.py
│   └── validator.py
├── exports/
├── logs/
├── config.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## MySQL Setup

Create the database and table in MySQL Workbench:

```sql
CREATE DATABASE IF NOT EXISTS employee_management;

USE employee_management;

CREATE TABLE IF NOT EXISTS employees (
    employee_id VARCHAR(20) PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Go inside the project folder:

```bash
cd Employee-Management
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Set your MySQL password before running the project.

PowerShell:

```powershell
$env:DB_PASSWORD="your_mysql_password"
```

Optional variables:

```powershell
$env:DB_HOST="localhost"
$env:DB_USER="root"
$env:DB_NAME="employee_management"
```

## Run the Project

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home route |
| GET | `/employees` | Get all employees |
| GET | `/employees/{employee_id}` | Get employee by ID |
| POST | `/employees` | Add employee |
| PUT | `/employees/{employee_id}` | Update employee |
| DELETE | `/employees/{employee_id}` | Delete employee |

## Query Parameters

Get employees with pagination:

```text
/employees?page=1&size=10
```

Search by department:

```text
/employees?department=IT
```

Search by salary range:

```text
/employees?min_salary=30000&max_salary=80000
```

Sort by salary descending:

```text
/employees?sort_by=salary&order=desc
```

Combined example:

```text
/employees?department=IT&min_salary=30000&max_salary=90000&page=1&size=5&sort_by=salary&order=desc
```

## Sample Request Body

POST `/employees`

```json
{
  "employee_id": "E101",
  "name": "John",
  "email": "john@example.com",
  "department": "IT",
  "salary": 50000
}
```

PUT `/employees/E101`

```json
{
  "name": "John Smith",
  "email": "johnsmith@example.com",
  "department": "HR",
  "salary": 60000
}
```

## Standard API Response

Success response:

```json
{
  "success": true,
  "message": "Employee added successfully",
  "data": {}
}
```

Error response:

```json
{
  "success": false,
  "message": "Employee not found"
}
```

## Git Commands

Add changes:

```bash
git add README.md
```

Commit changes:

```bash
git commit -m "Updated README with API documentation"
```

Push to GitHub:

```bash
git push
```