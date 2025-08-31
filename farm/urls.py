from django.urls import path
from . import views

urlpatterns = [
    path('', views.cattle_list, name='cattle_list'),
]
