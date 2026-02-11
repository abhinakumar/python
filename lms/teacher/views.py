from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def teacher_home(request):
    return HttpResponse("This is Teacher Section")
