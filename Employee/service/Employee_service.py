from rest_framework.response import Response

from Employee.models import Employee

class EmployeeService:
    @staticmethod
    def create(data):
        employee = Employee.objects.create(
            first_name = data.get('first_name'),
            last_name = data.get('last_name'),
            dept = data.get('dept'),
            address = data.get('address'),
            ph_no = data.get('ph_no'),
        )
        return employee.emp_id

    @staticmethod
    def get_all():
        employees = Employee.objects.all()
        return list(employees.values())

    @staticmethod
    def check_employee(employee_id):
        try:
            employee = Employee.objects.get(emp_id=employee_id)
            return employee
        except Employee.DoesNotExist:
            return None

    @staticmethod
    def get_by_id(employee_id):
        EmployeeService.check_employee(employee_id)
        employee = Employee.objects.filter(emp_id=employee_id).values().first()
        return employee

    @staticmethod
    def update(employee_id, data):
        EmployeeService.check_employee(employee_id)
        Employee.objects.filter(emp_id=employee_id).update(
            first_name = data.get('first_name'),
            last_name = data.get('last_name'),
            dept = data.get('dept'),
            address = data.get('address'),
            ph_no = data.get('ph_no'),
        )

    @staticmethod
    def delete(employee_id):
        EmployeeService.check_employee(employee_id)
        Employee.objects.filter(emp_id=employee_id).delete()

