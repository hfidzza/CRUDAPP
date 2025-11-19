from django.urls import path
from . import views

urlpatterns = [
    path('', views.crud_app_list, name='crud_app_list'),
]