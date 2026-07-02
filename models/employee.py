class Employee:
    def __init__(self, employee_id, name, email, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.department = department
        self.salary = salary

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "salary": self.salary,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["employee_id"],
            data["name"],
            data["email"],
            data["department"],
            data["salary"],
        )

    def __str__(self):
        return (
            f"ID: {self.employee_id} | "
            f"Name: {self.name} | "
            f"Email: {self.email} | "
            f"Department: {self.department} | "
            f"Salary: {self.salary:.2f}"
        )