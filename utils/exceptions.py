class EmployeeManagementError(Exception):
    pass


class ValidationError(EmployeeManagementError):
    pass


class EmployeeNotFoundError(EmployeeManagementError):
    pass


class StorageError(EmployeeManagementError):
    pass