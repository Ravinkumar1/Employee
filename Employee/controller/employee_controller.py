from http.client import responses

from django.template.context_processors import request
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from ..serializers import EmployeeSerializer
from ..service.Employee_service import EmployeeService

@api_view(['POST', 'GET'])
def create_and_get_employee(request):
    employee_service = EmployeeService()
    if request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
                employee = employee_service.create(serializer.validated_data)
                return Response({"message": "Employee Created",'employee': employee},status = status.HTTP_201_CREATED)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == 'GET':
        employees = employee_service.get_all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response({"employees": serializer.data}, status=status.HTTP_200_OK)


@api_view(['GET', 'PUT', 'DELETE'])
def get_update_and_delete_employee_by_id(request,employee_id):
    employee_service = EmployeeService()
    if request.method == 'GET':
        employee = employee_service.get_by_id(employee_id)
        serializer = EmployeeSerializer(employee)
        return Response({"employee":serializer.data},status = status.HTTP_200_OK)
    elif request.method == 'PUT':
        employee = employee_service.update(employee_id, request.data)
        return Response({"message": "updated successfully"}, status=status.HTTP_200_OK)
    elif request.method == 'DELETE':
        employee = employee_service.delete(employee_id)
        return Response({"message": "Employee deleted successfully"},status = status.HTTP_204_NO_CONTENT)







