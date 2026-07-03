class Employee:
    def __init__(self, employee_id, name, email, department, salary, created_at=None):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.department = department
        self.salary = salary
        self.created_at = created_at

    def __str__(self):
        return (
            f"ID: {self.employee_id} | "
            f"Name: {self.name} | "
            f"Email: {self.email} | "
            f"Department: {self.department} | "
            f"Salary: {self.salary:.2f}"
        )