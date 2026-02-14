from django.urls import path
from . import views

urlpatterns = [
    path('facultyhome',views.facultyhome,name='facultyhome'),
    path('checkfacultylogin',views.checkfacultylogin,name='checkfacultylogin'),
    path('facultycourses',views.facultycourses,name='facultycourses'),
    path('facultychangepwd', views.facultychangepwd, name='facultychangepwd'),
    path('facultyupdatepwd',views.facultyupdatepwd,name='facultyupdatepwd'),
    path('facultyattendence',views.facultyattendence,name='facultyattendence'),
    path('facultyenterattendence',views.facultyenterattendence,name='facultyenterattendence'),
    ]