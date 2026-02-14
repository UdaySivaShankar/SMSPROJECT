from django.http import HttpResponse
from django.shortcuts import render
from django.db.models import Q
#from adminapp.models import Admin



def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def contact(request):
    return render(request,"contact.html")
def login(request):
    return render(request,"login.html")
def studentlogin(request):
     return render(request, "studentlogin.html")
def facultylogin(request):
     return render(request, "facultylogin.html")


       # return HttpResponse("Login failed")