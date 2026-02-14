from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
from adminapp.models import faculty,FacultyCourseMapping
#from .forms import AddFacultyForm, AddStudentForm
from django.db.models import Q

from .forms import AttendenceForm


# Create your views here.
def facultyhome(request):
    fid = request.session["fid"]
    return render(request,"facultythome.html",{"fid":fid})

def checkfacultylogin(request):
    fid = request.POST["fid"]  # request.GET["uname"]
    # {% csrf_token %} no need to add it after the form, if using get
    pwd = request.POST["password"]
    flag = faculty.objects.filter(Q(facultid=fid) & Q(password=pwd))
    print("hey user")
    if(flag):
       print("login success")
       request.session["fid"] = fid
       return render(request, "facultyhome.html",{"fid":fid})
    else:
        msg = "Login Failed"
        return render(request, "facultylogin.html", {"msg": msg})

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

def facultyattendence(request):
    fid = request.session["fid"]
    year = request.POST["year"]
    sec = request.POST["sec"]
    flag = faculty.objects.filter(Q(facultid=fid) & Q(year=year) & Q(sec=sec))
    if flag:
        return render(request, "facultyenterattendence.html", {"fid": fid, "year": year, "sec": sec})
    else:
        msg="You entered Wrong Year or Section"
        return render(request, "facultyattendence.html", {"fid": fid,"msg":msg})

        # if form1.is_valid():
        #   form1.save()
            #return HttpResponse("Faculty Added Successfully")
           # msg="Faculty Added Successfully"
        #return render(request, "facultyenterattendence.html", {"form": form,"fid":fid})
    #else:
        return render(request, "facultyenterattendence.html", {"form": form, "fid": fid})
            #msg = "Failed to Add Faculty"
            #return render(request, "addstudent.html", {"form": form, "msg": msg, "adminuname": fid})

   # return render(request,"addfaculty.html",{"form":form,"adminuname":auname})
def facultyenterattendence(request):
    fid = request.session["fid"]
    #year = request.POST["year"]
  #  sec = request.POST["sec"]
   # flag = faculty.objects.filter(Q(facultid=fid) & Q(year=year) & Q(sec=sec))
    #if flag:
     #   return render(request, "facultyenterattendence.html", {"fid": fid, "year": year, "sec": sec})
    #else:
     #   msg="You entered Wrong Year or Section"
    return render(request, "facultyenterattendence.html", {"fid": fid})


