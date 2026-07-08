from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.db.models import Q
#from adminapp.models import User

#from adminapp.models import Admin
from adminapp.models import student,faculty,Admin



def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def contact(request):
    return render(request,"contact.html")
def login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']
        role = request.POST['role']

        # STUDENT LOGIN
        if role == "student":

            try:

                std = student.objects.get(
                    fullname=username,
                    password=password
                )

                # SESSION
                request.session["sid"] = std.studentid
                request.session["sname"] = std.fullname

                return redirect(
                    'studenthome'
                )

            except student.DoesNotExist:

                return render(
                    request,
                    'login.html',
                    {'error': 'Invalid Student Credentials'}
                )

        # FACULTY LOGIN
        elif role == "faculty":

            print(username)
            print(password)

            try:

                fac = faculty.objects.get(
                    fullname=username,
                    password=password
                )

                print("Faculty Found")

                request.session["fid"] = fac.facultid
                request.session["fname"] = fac.fullname

                return redirect('facultyhome')

            except faculty.DoesNotExist:

                print("Faculty Not Found")

                return render(
                    request,
                    'login.html',
                    {'error': 'Invalid Faculty Credentials'}
                )

        # ADMIN LOGIN
        elif role == "admin":

            try:

                adm = Admin.objects.get(
                    username=username,
                    password=password
                )

                # SESSION
                request.session["auname"] = adm.username

                return redirect('adminhome')

            except Admin.DoesNotExist:

                return render(
                    request,
                    'login.html',
                    {'error': 'Invalid Admin Credentials'}
                )

    return render(request, 'login.html')