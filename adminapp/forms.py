from django import forms

from .models import faculty,student


class AddFacultyForm(forms.ModelForm):
    class Meta:
        model=faculty
        fields="__all__"
        exclude={"password"}
        labels={"facultid":"Enter Faculty id","gender":"Select Gender"}

class AddStudentForm(forms.ModelForm):
    class Meta:
        model=student
        fields="__all__"
        exclude={"password"}

class StudentForm(forms.ModelForm):
    class Meta:
        model = student
        fields = "__all__"
        exclude = {"studentid"}