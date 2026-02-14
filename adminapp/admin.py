from django.contrib import admin
from .models import Admin, Course, student, faculty, FacultyCourseMapping

# Register your models here.
admin.site.register(Admin)
admin.site.register(Course)
admin.site.register(student)
admin.site.register(faculty)
admin.site.register(FacultyCourseMapping)


