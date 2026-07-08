from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.http import HttpResponse
from adminapp.models import faculty,FacultyCourseMapping, Attendance, student, Course, Marks
#from .forms import AddFacultyForm, AddStudentForm
from django.db.models import Q
from datetime import date
from .forms import AttendenceForm


# Create your views here.
def facultyhome(request):
    fid = request.session["fid"]
    fac = faculty.objects.get(facultid=fid)
    return render(request,"facultyhome.html",{"fid":fid,"fac":fac})


def facultycourses(request):
    fid = request.session["fid"]
    mappingcourses=FacultyCourseMapping.objects.all()
    fmcourses=[]
    for x in mappingcourses:
        if(x.faculty1.facultid==int(fid)):
            fmcourses.append(x)
            print(x.faculty1.facultid)
            print(x.course1.coursetitle)

    print(fmcourses)
    dir(fmcourses)
    count=len(fmcourses)
    return render(request,"facultycourses.html",{"fid":fid,"fmcourses":fmcourses,"count":count})

def facultychangepwd(request):
    fid = request.session["fid"]
    return render(request,"facultychangepwd.html",{"fid":fid})

def facultyupdatepwd(request):
    fid = request.session["fid"]
    opwd = request.POST["opwd"]
    npwd = request.POST["npwd"]
    flag=faculty.objects.filter(Q(facultid=fid)&Q(password=opwd))
    if flag:
        faculty.objects.filter(facultid=fid).update(password=npwd)
        msg="Password Updated Sucessfully"
    else:
        msg="Old Password is Incorrect"

    return render(request,"facultychangepwd.html",{"fid":fid,"msg":msg})

from adminapp.models import FacultyCourseMapping

from adminapp.models import (
    FacultyCourseMapping,
    Course,
    student,
    Attendance
)

from datetime import date

def postattendance(request):

    fid = request.session['fid']

    fac = faculty.objects.get(
        facultid=fid
    )

    # ONLY FACULTY MAPPED COURSES

    mappings = FacultyCourseMapping.objects.filter(
        faculty1=fac
    )

    courses = [m.course1 for m in mappings]

    students = []

    selected_course = None

    # SUBJECT SELECTED

    if request.method == "POST":

        courseid = request.POST.get('course')

        selected_course = Course.objects.get(
            id=courseid
        )

        # GET FACULTY-COURSE MAPPING

        mapping = FacultyCourseMapping.objects.get(
            faculty1=fac,
            course1=selected_course
        )

        # FILTER STUDENTS BY SECTION

        students = student.objects.filter(
            department=selected_course.department,
            semester=selected_course.semester,
            section=mapping.sec
        )

        # SAVE ATTENDANCE

        if 'saveattendance' in request.POST:

            for s in students:

                status = request.POST.get(
                    str(s.studentid)
                )

                Attendance.objects.create(
                    student=s,
                    faculty=fac,
                    course=selected_course,
                    date=date.today(),
                    status=status
                )

            return render(
                request,
                'attendance_success.html'
            )

    return render(
        request,
        'postattendance.html',
        {
            'courses': courses,
            'students': students,
            'selected_course': selected_course
        }
    )


def postmarks(request):

    fid = request.session['fid']

    fac = faculty.objects.get(
        facultid=fid
    )

    # ONLY MAPPED COURSES

    mappings = FacultyCourseMapping.objects.filter(
        faculty1=fac
    )

    courses = [m.course1 for m in mappings]

    students = student.objects.filter(
        department=fac.department,
        semester=fac.semester
    )

    if request.method == 'POST':

        courseid = request.POST['course']

        course = Course.objects.get(
            id=courseid
        )

        for s in students:

            i1 = float(
                request.POST.get(f'i1_{s.studentid}', 0)
            )

            i2 = float(
                request.POST.get(f'i2_{s.studentid}', 0)
            )

            ass = float(
                request.POST.get(f'ass_{s.studentid}', 0)
            )

            lab = float(
                request.POST.get(f'lab_{s.studentid}', 0)
            )

            total = i1 + i2 + ass + lab

            Marks.objects.create(
                student=s,
                faculty=fac,
                course=course,
                internal1=i1,
                internal2=i2,
                assignment=ass,
                lab=lab,
                total=total
            )

        return render(
            request,
            'marks_success.html'
        )

    return render(
        request,
        'postmarks.html',
        {
            'students': students,
            'courses': courses
        }
    )