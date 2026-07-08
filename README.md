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
