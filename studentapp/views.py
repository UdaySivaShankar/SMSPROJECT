from django.shortcuts import render,redirect
from django.http import HttpResponse
from adminapp.models import student,Course,faculty
from facultyapp.models import coursecontent
#from .forms import AddFacultyForm, AddStudentForm
from django.db.models import Q

# Create your views here.
def checkstudentlogin(request):
    sid = request.POST["sid"]  # request.GET["uname"]
    # {% csrf_token %} no need to add it after the form, if using get
    pwd = request.POST["password"]
    flag = student.objects.filter(Q(studentid=sid) & Q(password=pwd))
    print("hey user")
    if(flag):
       print("login success")
       request.session["sid"] = sid
       std = student.objects.get(studentid=sid)
       print(std.fullname)
       return render(request, "studenthome.html",{"sid":sid,"std":std})
    else:
        msg = "Login Failed"
        return render(request, "login.html", {"msg": msg})

def studenthome(request):
    sid = request.session["sid"]
    std=student.objects.get(studentid=sid)
    print(std.fullname)
    return render(request,"studenthome.html",{"sid":sid,"std":std})

def viewcourses(request):
    sid = request.session["sid"]
    count = Course.objects.count()
    courses = Course.objects.all()
    return render(request,"viewcourses.html",{"coursedata":courses,"count":count,"sid":sid})

def viewfaculty(request):
    sid = request.session["sid"]
    count = faculty.objects.count()
    facultys = faculty.objects.all()
    return render(request,"viewfaculty.html",{"facultydata":facultys,"count":count,"sid":sid})

def studentchangepwd(request):
    sid = request.session["sid"]
    return render(request,"studentchangepwd.html",{"sid":sid})

def studentupdatepwd(request):
    sid = request.session["sid"]
    opwd = request.POST["opwd"]
    npwd = request.POST["npwd"]
    flag=student.objects.filter(Q(studentid=sid)&Q(password=opwd))
    if flag:
        student.objects.filter(studentid=sid).update(password=npwd)
        msg="Password Updated Sucessfully"
    else:
        msg="Old Password is Incorrect"

    return render(request,"facultychangepwd.html",{"sid":sid,"msg":msg})

def studentcourses(request):
    sid = request.session["sid"]
    return render(request, "studentcourses.html", {"sid": sid})


def studentcoursecontent(request):
    sid = request.session["sid"]
    content=coursecontent.objects.all()
    return render(request, "studentcoursecontent.html", {"sid": sid,"content":content})

def displaystudentcourses(request):
    sid=request.session["sid"]
    ay=request.POST["ay"]
    sem=request.POST["sem"]
    courses=Course.objects.filter(Q(academicyear=ay)&Q(semester=sem))

    return render(request,"displaystudentcourses.html",{"courses":courses,"sid":sid})