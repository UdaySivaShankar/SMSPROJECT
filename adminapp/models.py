from django.db import models
class Admin(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=100,blank=False,unique=True)
    password=models.CharField(max_length=100,blank=False)
    class Meta:
        db_table="admin_table"
class Course(models.Model):
    id = models.AutoField(primary_key=True)
    department_choices = (("CSE", "cse"), ("ECE", "ece"), ("CSM", "csm"), ("AIDS", "aids"), ("MECH", "mech"))
    department = models.CharField(max_length=100, blank=False,choices=department_choices)
    program_choices = (("B-Tech", "B-Tech"), ("M-Tech", "M-Tech"))
    program = models.CharField(max_length=50, blank=False, choices=program_choices)  # btech or mtech
    academic_choices = (("2022", "2022"), ("2023", "2023"), ("2024", "2024"), ("2025", "2025"))
    academicyear = models.CharField(max_length=20, blank=False,choices=academic_choices)
    year = models.IntegerField(blank=False)
    sem_choices = (("1", "1"), ("2", "2"))
    semester = models.CharField(max_length=10, blank=False,choices=sem_choices)
    coursecode = models.CharField(max_length=20, blank=False)
    coursetitle = models.CharField(max_length=100, blank=False)
    ltps = models.CharField(max_length=10,blank=False)
    credits = models.FloatField(blank=False)
    class Meta:
        db_table="course_table"

    def __str__(self):
        return str(self.coursetitle)

class student(models.Model):
    id=models.AutoField(primary_key=True)
    studentid=models.BigIntegerField(blank=False,unique=True)
    fullname=models.CharField(max_length=100,blank=False)
    gender_choices = (("male", "male"), ("female", "female"))
    gender= models.CharField(max_length=10, blank=False,choices=gender_choices)
    department_choices = (("CSE", "cse"), ("ECE", "ece"), ("CSM", "csm"), ("AIDS", "aids"), ("MECH", "mech"))
    department= models.CharField(max_length=50, blank=False,choices=department_choices)
    program_choices = (("B-Tech", "B-Tech"), ("M-Tech", "M-Tech"))
    program= models.CharField(max_length=50, blank=False,choices=program_choices)#btech or mtech
    year = models.IntegerField(blank=False)
    sem_choices = (("1", "1"), ("2", "2"))
    semester= models.CharField(max_length=10, blank=False,choices=sem_choices)
    password = models.CharField(max_length=100, blank=False,default="123")
    email = models.CharField(max_length=100, blank=False, unique=True)
    contact = models.CharField(max_length=10, blank=False,unique=True)
    sec_choices=(("A","A"),("B","B"),("C","C"))
    sec=models.CharField(max_length=10,choices=sec_choices)
    class Meta:
        db_table="student_table"

class faculty(models.Model):
    id=models.AutoField(primary_key=True)
    facultid=models.BigIntegerField(blank=False,unique=True)
    fullname=models.CharField(max_length=100,blank=False)
    gender_choices = (("male", "male"), ("female", "female"))
    gender = models.CharField(max_length=10, blank=False, choices=gender_choices)
    department_choices = (("CSE", "cse"), ("ECE", "ece"), ("CSM", "csm"), ("AIDS", "aids"), ("MECH", "mech"))
    department = models.CharField(max_length=100, blank=False, choices=department_choices)
    qualification_choices = (("PHD.", "PHD."), ("M-Tech.", "M-Tech."))
    qualification= models.CharField(max_length=50, blank=False,choices=qualification_choices)
    designation_choices = (("Prof.", "Professor"), ("Assoc.Prof.", "Associate professor"), ("Asst.Prof>", "Assistant Professor"))
    designation= models.CharField(max_length=50, blank=False,choices=designation_choices)
    year = models.IntegerField(blank=False)
    sem_choices = (("1", "1"), ("2", "2"))
    semester = models.CharField(max_length=10, blank=False, choices=sem_choices)
    password = models.CharField(max_length=100, blank=False,default="123")
    email = models.CharField(max_length=100, blank=False, unique=True)
    contact = models.CharField(max_length=10, blank=False,unique=True)
    class Meta:
        db_table="faculty_table"

    def __str__(self):
        return str(self.fullname)

class FacultyCourseMapping(models.Model):

    mappingid = models.AutoField(primary_key=True)

    course1 = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    faculty1 = models.ForeignKey(
        faculty,
        on_delete=models.CASCADE
    )

    sec_choices = (
        ("A", "A"),
        ("B", "B"),
        ("C", "C")
    )

    sec = models.CharField(
        max_length=10,
        choices=sec_choices
    )

    class Meta:
        db_table = "facultycoursemapping_table"

    def __str__(self):

        return f"{self.course1.coursetitle} - {self.faculty1.fullname} - Section {self.sec}"

class Session(models.Model):
    date = models.DateField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    year = models.IntegerField()
    sec = models.CharField(max_length=1, choices=FacultyCourseMapping.sec_choices)
    period = models.IntegerField(choices=[(1, 'Period 1'), (2, 'Period 2'), (3, 'Period 3'), (4, 'Period 4')])
    faculty_mapping = models.ForeignKey(FacultyCourseMapping, on_delete=models.CASCADE)

    class Meta:
        unique_together = ['date', 'course', 'year', 'sec', 'period']
        db_table = "classsession_table"

class Attendance(models.Model):
    id = models.AutoField(primary_key=True)

    student = models.ForeignKey(student, on_delete=models.CASCADE)
    faculty = models.ForeignKey(faculty, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    date = models.DateField()

    status_choices = (
        ("Present", "Present"),
        ("Absent", "Absent"),
    )

    status = models.CharField(max_length=10, choices=status_choices)

    class Meta:
        db_table = "attendance_table"

class Marks(models.Model):
    id = models.AutoField(primary_key=True)

    student = models.ForeignKey(student, on_delete=models.CASCADE)
    faculty = models.ForeignKey(faculty, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    internal1 = models.FloatField(default=0)
    internal2 = models.FloatField(default=0)
    assignment = models.FloatField(default=0)
    lab = models.FloatField(default=0)

    total = models.FloatField(default=0)

    class Meta:
        db_table = "marks_table"
