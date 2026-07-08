from django.urls import path
from . import views

urlpatterns = [
    path('studenthome',views.studenthome,name='studenthome'),
    path('studentviewcourses',views.studentviewcourses,name='studentviewcourses'),
    path('viewfaculty', views.viewfaculty, name='viewfaculty'),
    path('studentchangepwd', views.studentchangepwd, name='studentchangepwd'),
    path('studentupdatepwd', views.studentupdatepwd, name='studentupdatepwd'),
    path('studentcourses', views.studentcourses, name='studentcourses'),
    path('studentcoursecontent', views.studentcoursecontent, name='studentcoursecontent'),
    path('displaystudentcourses', views.displaystudentcourses, name='displaystudentcourses'),
    path('viewattendance', views.viewattendance, name='viewattendance'),
    path('viewmarks', views.viewmarks, name='viewmarks'),
    ]