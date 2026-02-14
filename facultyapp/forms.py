from django import forms

from .models import coursecontent
from adminapp.models import Session


class AddCoureContentForm(forms.ModelForm):
    class Meta:
        model=coursecontent
        fields="__all__"

class AttendenceForm(forms.ModelForm):
    class Meta:
        model=Session
        fields="__all__"