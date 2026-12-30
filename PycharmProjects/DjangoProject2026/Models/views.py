from django.http import HttpResponseRedirect
from django.shortcuts import render
from .models import Employee

def get_employee(request):
    employees = Employee.objects.all()
    return render(request,'Models/employeedetails.html',context={'employees':employees})


def register_employee(request):
    if request.method == 'POST':
        if(request.post.get('emp_name') and request.post.get('emp_id') and request.post.get('emp_role')):
            employee = Employee()
            employee.emp_name = request.post.get('emp_name')
            employee.emp_id = request.post.get('emp_id')
            employee.emp_role = request.post.get('emp_role')
            employee.save()

            return HttpResponseRedirect("<h2>Successfully Stored "
                                        '<a> hrf ='/models/'>Click here </a>'
                                        'To see all details </h2>')

    form = EmployeeForm()
    return render(request,"Models/register.html",context={"form":form})




