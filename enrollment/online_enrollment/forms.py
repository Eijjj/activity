from django import forms
from .models import Student, Student_Subject


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

class StudentSubjectForm(forms.ModelForm):
    class Meta:
        model = Student_Subject
        fields = '__all__'