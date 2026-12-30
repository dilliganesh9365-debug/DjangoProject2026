import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "DjangoProject.settings")
import django
django.setup()
from faker import Faker
from CRUDApp.models import Employee
from random import radiant

fake = Faker()
def generate_data():
    emp_id = radiant(1000,9999)
    Employee.objects.create(
        emp_ID = emp_id,
        defaults={
            "name" : fake.name(),
            "phno" : fake.phone_number(),[:15],
            "email" : fake.unique.email(),
            "address" : fake.address(),[:500]
        }
    )

num = int(input("Enter a Employee data needed :"))
for i in range(num):
    generate_data()
print(f"{num} fake employee records processed!")

