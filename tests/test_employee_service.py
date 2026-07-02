import unittest

from services.employee_service import EmployeeService


class TestEmployeeService(unittest.TestCase):
    def setUp(self):
        self.service = EmployeeService()
        self.service.employees = []

    def test_add_employee(self):
        employee = self.service.add_employee(
            "E101", "Asha", "asha@example.com", "HR", 45000
        )
        self.assertEqual(employee.name, "Asha")

    def test_search_by_name(self):
        self.service.add_employee("E102", "Ravi", "ravi@example.com", "IT", 55000)
        result = self.service.search_by_name("Ravi")
        self.assertEqual(len(result), 1)

    def test_filter_by_salary_range(self):
        self.service.add_employee("E103", "Mira", "mira@example.com", "Finance", 70000)
        result = self.service.filter_by_salary_range(60000, 80000)
        self.assertEqual(len(result), 1)

    def test_sort_by_salary(self):
        self.service.add_employee("E104", "Dev", "dev@example.com", "IT", 30000)
        self.service.add_employee("E105", "Nia", "nia@example.com", "HR", 90000)
        result = self.service.sort_employees("salary", descending=True)
        self.assertEqual(result[0].name, "Nia")


if __name__ == "__main__":
    unittest.main()