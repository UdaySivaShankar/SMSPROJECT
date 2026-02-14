from django.db import models

from adminapp.models import faculty,Course


class coursecontent(models.Model):
    id=models.AutoField(primary_key=True)
    faculty1=models.ForeignKey(faculty,blank=False,on_delete=models.CASCADE)
    course1 = models.ForeignKey(Course, blank=False, on_delete=models.CASCADE)
    description=models.TextField(max_length=1000,blank=False)
    link=models.CharField(max_length=100,blank=False)
    contentimage=models.FileField(blank=False,upload_to="coursecontent")

    class Meta:
        db_table ="coursecontent table"

