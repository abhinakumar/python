from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def student_home(request):
    return HttpResponse("This is Student Section")
