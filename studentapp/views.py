from django.shortcuts import render,redirect
from django.http import HttpResponse
from adminapp.models import student,Course,faculty,Attendance,Marks
from facultyapp.models import coursecontent
#from .forms import AddFacultyForm, AddStudentForm
from django.db.models import Q

# Create your views here.

def studenthome(request):
    sid = request.session["sid"]
    std=student.objects.get(studentid=sid)
    print(std.fullname)
    return render(request,"studenthome.html",{"sid":sid,"std":std})

def studentviewcourses(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    count = Course.objects.count()
    courses = Course.objects.all()
    return render(request,"studentviewcourses.html",{"coursedata":courses,"count":count,"sid":sid,"std":std})

def viewfaculty(request):
    sid = request.session["sid"]
    count = faculty.objects.count()
    facultys = faculty.objects.all()
    return render(request,"viewfaculty.html",{"facultydata":facultys,"count":count,"sid":sid})

def studentchangepwd(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    return render(request,"studentchangepwd.html",{"sid":sid,"std": std})

def studentupdatepwd(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    opwd = request.POST["opwd"]
    npwd = request.POST["npwd"]
    flag=student.objects.filter(Q(studentid=sid)&Q(password=opwd))
    if flag:
        student.objects.filter(studentid=sid).update(password=npwd)
        msg="Password Updated Sucessfully"
    else:
        msg="Old Password is Incorrect"

    return render(request,"facultychangepwd.html",{"sid":sid,"msg":msg,"std": std})

def studentcourses(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    return render(request, "studentcourses.html", {"sid": sid,"std": std})


def studentcoursecontent(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    content=coursecontent.objects.all()
    return render(request, "studentcoursecontent.html", {"sid": sid,"content":content,"std": std})

def displaystudentcourses(request):
    sid=request.session["sid"]
    std = student.objects.get(studentid=sid)
    ay=request.POST["ay"]
    sem=request.POST["sem"]
    courses=Course.objects.filter(Q(academicyear=ay)&Q(semester=sem))

    return render(request,"displaystudentcourses.html",{"courses":courses,"sid":sid,"std": std})
from django.shortcuts import render, redirect
from adminapp.models import student


def studentlogin(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            s = student.objects.get(email=email, password=password)

            request.session['student_id'] = s.id
            request.session['student_name'] = s.fullname

            return redirect('studenthome')

        except:
            return render(request, 'studentlogin.html', {
                'msg': 'Invalid Login'
            })

    return render(request, 'studentlogin.html')

def viewattendance(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    attendance = Attendance.objects.filter(student=std)
    return render(request, 'viewattendance.html', {'attendance': attendance,"std": std})

def viewmarks(request):
    sid = request.session["sid"]
    std = student.objects.get(studentid=sid)
    marks = Marks.objects.filter(student=std)
    return render(request, 'viewmarks.html', {
        'marks': marks,"std": std
    })