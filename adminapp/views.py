from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Admin,Course,student,faculty,FacultyCourseMapping
from .forms import AddFacultyForm, AddStudentForm, StudentForm
from django.db.models import Q


def adminhome(request):
    auname = request.session["auname"]
    return render(request,"adminhome.html",{"adminuname":auname})
def adminstudent(request):
    auname=request.session["auname"]
    return render(request,"adminstudent.html",{"adminuname":auname})
def adminfaculty(request):
    auname = request.session["auname"]
    return render(request,"adminfaculty.html",{"adminuname":auname})
def admincourse(request):
    auname = request.session["auname"]
    return render(request,"admincourse.html",{"adminuname":auname})

def viewstudents(request):
    auname = request.session["auname"]
    count=student.objects.count()
    students= student.objects.all()
    return render(request,"viewstudents.html",{"studentdata":students,"count":count,"adminuname":auname})

def viewfaculty(request):
    auname = request.session["auname"]
    count = faculty.objects.count()
    facultys = faculty.objects.all()
    return render(request,"viewfaculty.html",{"facultydata":facultys,"count":count,"adminuname":auname})
def viewcourses(request):
    auname = request.session["auname"]
    count = Course.objects.count()
    courses = Course.objects.all()
    return render(request,"viewcourses.html",{"coursedata":courses,"count":count,"adminuname":auname})
def logout(request):
    auname = request.session["auname"]
    return render(request,"login.html",{"adminuname":auname})
def addcourse(request):
    auname = request.session["auname"]
    return render(request,"addcourse.html",{"adminuname":auname})
def updatecourse(request):
    auname = request.session["auname"]
    count = Course.objects.count()
    courses = Course.objects.all()
    return render(request,"updatecourse.html",{"adminuname":auname,"courses":courses,"count":count})
def insertcourse(request):
    if request.method=="POST":
        dept=request.POST["dept"]
        program=request.POST["program"]
        academicyear=request.POST["academicyear"]
        year=request.POST["year"]
        sem=request.POST["sem"]
        code=request.POST["code"]
        title=request.POST["title"]
        ltps=request.POST["ltps"]
        credits = request.POST["credits"]

        course=Course(department=dept,program=program,academicyear=academicyear,year=year,semester=sem,coursecode=code,coursetitle=title,credits=credits,ltps=ltps)

        Course.save(course)

        msg="Course Added Successfully"

        return render(request,"addcourse.html",{"message":msg})

def deletecourse(request):
    auname = request.session["auname"]
    count = Course.objects.count()
    courses = Course.objects.all()
    return render(request, "deletecourse.html", {"coursedata": courses, "count": count,"adminuname":auname})
# Create your views here.
def coursedeletion(request,cid):
    Course.objects.filter(id=cid).delete()

    return redirect("deletecourse")

def addfaculty(request):
    auname = request.session["auname"]
    form=AddFacultyForm()
    if request.method=="POST":
        form1=AddFacultyForm(request.POST)
        if form1.is_valid():
            form1.save()
            #return HttpResponse("Faculty Added Successfully")
            msg="Faculty Added Successfully"
            return render(request, "addfaculty.html", {"form": form, "msg": msg,"adminuname":auname})
        else:
            msg = "Failed to Add Faculty"
            return render(request, "addstudent.html", {"form": form, "msg": msg, "adminuname": auname})

    return render(request,"addfaculty.html",{"form":form,"adminuname":auname})

def deletefaculty(request):
    auname = request.session["auname"]
    count = faculty.objects.count()
    staff = faculty.objects.all()
    return render(request, "deletefaculty.html", {"facultydata":staff, "count": count,"adminuname":auname})
# Create your views here.
def facultydeletion(request,fid):
    faculty.objects.filter(id=fid).delete()
    return redirect("deletefaculty")

def addstudent(request):
    auname = request.session["auname"]
    form=AddStudentForm()
    if request.method=="POST":
        form1=AddStudentForm(request.POST)
        if form1.is_valid():
            form1.save()
            #return HttpResponse("Faculty Added Successfully")
            msg="Student Added Successfully"
            return render(request, "addstudent.html", {"form": form, "msg": msg,"adminuname":auname})
        else:
            msg = "Failed to Add Student"
            return render(request, "addstudent.html", {"form": form, "msg": msg, "adminuname": auname})

    return render(request,"addstudent.html",{"form":form,"adminuname":auname})


def checkadminlogin(request):
    adminuname = request.POST["uname"]  # request.GET["uname"]
    # {% csrf_token %} no need to add it after the form, if using get
    adminpwd = request.POST["password"]
    flag = Admin.objects.filter(Q(username=adminuname) & Q(password=adminpwd))
    print("hey user")
    if(flag):
       print("login success")
       request.session["auname"] = adminuname
       return render(request, "adminhome.html",{"adminuname":adminuname})
    else:
        msg = "Login Failed"
        return render(request, "login.html", {"msg": msg})

def deletestudent(request):
    auname = request.session["auname"]
    count = student.objects.count()
    staff = student.objects.all()
    return render(request, "deletestudent.html", {"studentdata":staff, "count": count,"adminuname":auname})
# Create your views here.
def studentdeletion(request,sid):
    student.objects.filter(id=sid).delete()
    return redirect("deletestudent")

def adminchangepwd(request):
    auname = request.session["auname"]
    return render(request,"adminchangepwd.html",{"adminuname":auname})

def adminupdatepwd(request):
    auname = request.session["auname"]
    opwd=request.POST["opwd"]
    npwd=request.POST["npwd"]
    flag=Admin.objects.filter(Q(username=auname)&Q(password=opwd))
    if flag:
        Admin.objects.filter(username=auname).update(password=npwd)
        msg="Password Updated Sucessfully"
    else:
        msg="Old Password is Incorrect"

    return render(request,"adminchangepwd.html",{"adminuname":auname,"msg":msg})

def courseupdation(request,cid):
    auname = request.session["auname"]
    return render(request,"courseupdation.html",{"cid":cid,"adminuname":auname})

def courseupdated(request):
    auname = request.session["auname"]
    cid =request.POST["cid"]
    ccode =request.POST["ccode"]
    cltps = request.POST["ltps"]
    ccredits = request.POST["credits"]
    Course.objects.filter(id=cid).update(coursecode=ccode,ltps=cltps,credits=ccredits)
    msg="Updated Successfully"
    return render(request,"courseupdation.html",{"adminuname":auname,"msg":msg})


def updatestudent(request):
    auname = request.session["auname"]
    count = student.objects.count()
    staff = student.objects.all()
    return render(request, "updatestudent.html", {"studentdata":staff, "count": count,"adminuname":auname})

def studentupdation(request,sid):
    auname = request.session["auname"]
    std=get_object_or_404(student,pk=sid)
    if request.method=="POST":
        form=StudentForm(request.POST,instance=std)
        if form.is_valid():
            form.save()
            return HttpResponse("Student Updated Sucessfully")
        else:
            return HttpResponse("Update Failed")
    else:
        form=StudentForm(instance=std)


    return render(request,"studentupdated.html",{"form":form,"adminuname":auname})

# views.py

from django.shortcuts import render, redirect
from adminapp.models import (
    FacultyCourseMapping,
    faculty,
    Course
)

def facultycoursemapping(request):

    auname = request.session["auname"]

    faculties = faculty.objects.all()

    courses = Course.objects.all()

    # SAVE MAPPING

    if request.method == "POST":

        facultyid = request.POST["faculty"]

        courseid = request.POST["course"]
        print(request.POST)
        sec = request.POST["sec"]

        faculty_obj = faculty.objects.get(
            facultid=facultyid
        )

        course_obj = Course.objects.get(
            id=courseid
        )

        FacultyCourseMapping.objects.create(
            faculty1=faculty_obj,
            course1=course_obj,
            sec=sec
        )

        return redirect('facultycoursemapping')

    # DISPLAY ALL MAPPINGS

    fmcourses = FacultyCourseMapping.objects.all()

    return render(
        request,
        "facultycoursemapping.html",
        {
            "adminuname": auname,
            "fmcourses": fmcourses,
            "faculties": faculties,
            "courses": courses
        }
    )
def deletefacultymapping(request, id):

    FacultyCourseMapping.objects.get(
        mappingid=id
    ).delete()

    return redirect('facultycoursemapping')