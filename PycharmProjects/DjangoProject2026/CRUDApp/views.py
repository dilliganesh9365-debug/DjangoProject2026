from django.shortcuts import render
from .models import Employee

# Create your views here.

def get_employees(request):
    employees = Employee.objects.all()
    return render(request, 'CRUDApp\getemployees.html', {'employees': employees})