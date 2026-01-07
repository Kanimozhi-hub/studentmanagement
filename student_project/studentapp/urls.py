from django.urls import path
from .views import home, student_list_create, student_detail

urlpatterns = [
    path('', home),
    path('api/students/', student_list_create),
    path('api/students/<int:pk>/', student_detail),
]
