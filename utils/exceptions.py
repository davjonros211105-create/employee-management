class EmployeeManagementError(Exception):
    pass


class ValidationError(EmployeeManagementError):
    pass


class EmployeeNotFoundError(EmployeeManagementError):
    pass


class StorageError(EmployeeManagementError):
    pass


class DatabaseConnectionError(EmployeeManagementError):
    pass


class DatabaseQueryError(EmployeeManagementError):
    pass


class DuplicateEmployeeError(EmployeeManagementError):
    pass