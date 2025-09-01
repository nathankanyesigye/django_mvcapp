from django.urls import path
from . import views

urlpatterns = [
    path('', views.cattle_list, name='cattle_list'),
    path('edit/<int:id>/', views.edit_cattle, name='edit_cattle'),
    path('delete/<int:id>/', views.delete_cattle, name='delete_cattle'),
]