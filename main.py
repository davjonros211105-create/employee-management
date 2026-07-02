from config import APPLICATION_NAME
from services.employees_service import EmployeeService
from utils.exceptions import EmployeeManagementError
from utils.logger import setup_logger


def display_employees(employees):
    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print(employee)


def display_menu():
    print(f"\n========== {APPLICATION_NAME} ==========")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Sort Employees")
    print("7. Dashboard")
    print("8. Export Employees to CSV")
    print("9. Display Department-wise")
    print("10. Exit")


def add_employee(service):
    employee = service.add_employee(
        input("Employee ID: "),
        input("Name: "),
        input("Email: "),
        input("Department: "),
        input("Salary: "),
    )
    print(f"Employee added: {employee.name}")


def search_employee(service):
    print("1. ID")
    print("2. Name")
    print("3. Email")
    print("4. Department")
    print("5. Salary Range")

    choice = input("Choose search option: ")

    if choice == "1":
        display_employees([service.get_employee_by_id(input("Employee ID: "))])
    elif choice == "2":
        display_employees(service.search_by_name(input("Name: ")))
    elif choice == "3":
        employee = service.search_by_email(input("Email: "))
        display_employees([employee] if employee else [])
    elif choice == "4":
        display_employees(service.search_by_department(input("Department: ")))
    elif choice == "5":
        display_employees(
            service.filter_by_salary_range(
                input("Minimum salary: "),
                input("Maximum salary: "),
            )
        )
    else:
        print("Invalid option.")


def update_employee(service):
    employee_id = input("Employee ID to update: ")
    print("Leave blank to keep old value.")

    employee = service.update_employee(
        employee_id,
        input("New name: "),
        input("New email: "),
        input("New department: "),
        input("New salary: "),
    )
    print(f"Employee updated: {employee.name}")


def delete_employee(service):
    employee = service.delete_employee(input("Employee ID to delete: "))
    print(f"Employee deleted: {employee.name}")


def sort_employees(service):
    print("1. Employee ID")
    print("2. Name")
    print("3. Salary")

    options = {"1": "id", "2": "name", "3": "salary"}
    sort_by = options.get(input("Sort by: "))
    descending = input("Descending? y/n: ").lower() == "y"

    if not sort_by:
        print("Invalid option.")
        return

    display_employees(service.sort_employees(sort_by, descending))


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
    for department, employees in service.group_by_department().items():
        print(f"\nDepartment: {department}")
        display_employees(employees)


def main():
    logger = setup_logger()
    logger.info("Application Started")

    service = EmployeeService()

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
                path = service.export_to_csv()
                print(f"Employees exported to {path}")
            elif choice == "9":
                display_department_wise(service)
            elif choice == "10":
                logger.info("Application Closed")
                print("Thank you for using Employee Management.")
                break
            else:
                print("Invalid choice.")
        except EmployeeManagementError as error:
            print(f"Error: {error}")
        except Exception as error:
            logger.exception(error)
            print("Something went wrong. Please try again.")


if __name__ == "__main__":
    main()