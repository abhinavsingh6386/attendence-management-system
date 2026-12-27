from django import forms
from .models import Student, Subject

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["roll_number", "name", "department", "semester", "contact"]

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["code", "name", "faculty"]
