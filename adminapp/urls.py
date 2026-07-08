"""
URL configuration for smsproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from . import views

urlpatterns = [
    path('adminhome',views.adminhome,name='adminhome'),
    path('adminlogout',views.logout,name='adminlogout'),
    path('adminchangepwd',views.adminchangepwd,name='adminchangepwd'),
    path('checkadminlogin',views.checkadminlogin,name='checkadminlogin'),
    path('adminupdatepwd',views.adminupdatepwd,name='adminupdatepwd'),

    path('adminfaculty',views.adminfaculty,name='adminfaculty'),
    path('viewfaculty', views.viewfaculty, name='viewfaculty'),
    path('addfaculty', views.addfaculty, name='addfaculty'),
    path('deletefaculty', views.deletefaculty, name='deletefaculty'),
    path('facultydeletion/<int:fid>', views.facultydeletion, name='facultydeletion'),

    path('admincourse',views.admincourse,name='admincourse'),
    path('viewcourses',views.viewcourses,name='viewcourses'),
    path('addcourse', views.addcourse, name='addcourse'),
    path('insertcourse', views.insertcourse,name='insertcourse'),
    path('deletecourse', views.deletecourse,name='deletecourse'),
    path('coursedeletion/<int:cid>', views.coursedeletion,name='coursedeletion'),
    path('updatecourse', views.updatecourse, name='updatecourse'),
    path('courseupdation/<int:cid>', views.courseupdation,name='courseupdation'),
    path('courseupdated', views.courseupdated, name='courseupdated'),

    path('adminstudent', views.adminstudent, name='adminstudent'),
    path('viewstudents',views.viewstudents,name='viewstudents'),
    path('addstudent',views.addstudent,name='addstudent'),
    path('deletestudent', views.deletestudent,name='deletestudent'),
    path('updatestudent', views.updatestudent,name='updatestudent'),
    path('studentdeletion/<int:sid>', views.studentdeletion,name='studentdeletion'),
    path('studentupdation/<int:sid>', views.studentupdation,name='studentupdation'),
   # path('checkfacultylogin',views.checkfacultylogin,name='checkfacultylogin'),

    path('facultycoursemapping',views.facultycoursemapping,name='facultycoursemapping'),
    path('deletefacultymapping/<int:id>',views.deletefacultymapping,name='deletefacultymapping'),

]
