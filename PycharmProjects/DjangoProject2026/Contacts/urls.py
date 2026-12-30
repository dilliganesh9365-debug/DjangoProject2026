from django.urls import path
from .import views

urlpatterns = [
    path('', views.contact_list, name='contacts_list'),
    path('edit/<int:id>/', views.contact_update, name='contact_update'),
    path('delete/<int:id>/', views.contact_delete, name='contact_delete'),


]