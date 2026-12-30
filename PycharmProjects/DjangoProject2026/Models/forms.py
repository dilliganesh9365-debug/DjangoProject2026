from django import forms

class EmployeeForm(forms.ModelForm):
    emp_name = forms.CharField(max_length = 100)
    emp_id = forms.IntegerField
    emp_role = forms.CharField(max_length = 100)