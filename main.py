from database.db_connection import DatabaseConnection
from config import APPLICATION_NAME
from services.employee_service import EmployeeService
from utils.exceptions import EmployeeManagementError
from utils.logger import setup_logger


def display_menu():
    print(f"\n========== {APPLICATION_NAME} ==========")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Sort Employees by Salary")
    print("7. Dashboard")
    print("8. Export Employees to CSV")
    print("9. Display Department-wise")
    print("10. Exit")


def display_employees(employees):
    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print(employee)


def add_employee(service):
    service.add_employee(
        input("Enter employee ID: "),
        input("Enter name: "),
        input("Enter email: "),
        input("Enter department: "),
        input("Enter salary: "),
    )
    print("Employee added successfully.")


def search_employee(service):
    print("\nSearch By")
    print("1. Employee ID")
    print("2. Partial Name")
    print("3. Email")
    print("4. Department")

    choice = input("Enter choice: ")

    if choice == "1":
        employee = service.get_employee_by_id(input("Enter employee ID: "))
        display_employees([employee])
    elif choice == "2":
        employees = service.search_by_name(input("Enter name or part of name: "))
        display_employees(employees)
    elif choice == "3":
        employee = service.search_by_email(input("Enter email: "))
        display_employees([employee] if employee else [])
    elif choice == "4":
        employees = service.search_by_department(input("Enter department: "))
        display_employees(employees)
    else:
        print("Invalid search choice.")


def update_employee(service):
    employee_id = input("Enter employee ID to update: ")

    service.update_employee(
        employee_id,
        input("Enter new name: "),
        input("Enter new email: "),
        input("Enter new department: "),
        input("Enter new salary: "),
    )

    print("Employee updated successfully.")


def delete_employee(service):
    service.delete_employee(input("Enter employee ID to delete: "))
    print("Employee deleted successfully.")


def sort_employees(service):
    order = input("Sort salary descending? y/n: ").lower()
    descending = order == "y"
    employees = service.sort_by_salary(descending)
    display_employees(employees)


def show_dashboard(service):
    stats = service.get_dashboard_statistics()

    print("\n========== Dashboard ==========")
    print(f"Total Employees: {stats['total_employees']}")
    print(f"Total Salary Expense: {stats['total_salary_expense']:.2f}")
    print(f"Highest Salary: {stats['highest_salary']:.2f}")
    print(f"Lowest Salary: {stats['lowest_salary']:.2f}")
    print(f"Average Salary: {stats['average_salary']:.2f}")

    print("Employees per Department:")
    for department, count in stats["employees_per_department"].items():
        print(f"{department}: {count}")


def display_department_wise(service):
    departments = service.group_by_department()

    if not departments:
        print("No employees found.")
        return

    for department, employees in departments.items():
        print(f"\nDepartment: {department}")
        display_employees(employees)


def export_employees(service):
    export_file = service.export_to_csv()
    print(f"Employees exported successfully to {export_file}")


def main():
    logger = setup_logger()
    logger.info("Application Started")

    try:
        service = EmployeeService()
    except EmployeeManagementError as error:
        print(f"Error: {error}")
        return

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                add_employee(service)
            elif choice == "2":
                display_employees(service.get_all_employees())
            elif choice == "3":
                search_employee(service)
            elif choice == "4":
                update_employee(service)
            elif choice == "5":
                delete_employee(service)
            elif choice == "6":
                sort_employees(service)
            elif choice == "7":
                show_dashboard(service)
            elif choice == "8":
                export_employees(service)
            elif choice == "9":
                display_department_wise(service)
            elif choice == "10":
                logger.info("Application Closed")
                DatabaseConnection.close_connection()
                print("Thank you for using Employee Management.")
                break
            else:
                print("Invalid choice. Please try again.")

        except EmployeeManagementError as error:
            print(f"Error: {error}")
        except Exception as error:
            logger.exception("Unexpected error: %s", error)
            print("Something went wrong. Please try again.")


if __name__ == "__main__":
    main()