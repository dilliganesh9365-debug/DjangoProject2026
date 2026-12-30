from django.urls import path
from .views import get_employee, register_employee

urlpatterns = [
    path('',get_employee),
    path('register/',register_employee)
]