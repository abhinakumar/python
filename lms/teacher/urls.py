from django.urls import path
from .views import teacher_home

urlpatterns = [
    path('', teacher_home),
]
