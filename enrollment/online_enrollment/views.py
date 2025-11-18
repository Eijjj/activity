from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

def add_student (request):
    if request.method == 'POST':
        form = StudentForm (request.POSt)
        if form.is_valid():
            form.save()
            return redirect ('Student')
    else:
        form = StudentForm()
    return render (request, 'add_student.html',{'form':form})

def edit_student (request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm (request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect ('Student')
    else:
        form = StudentForm(instance=student)
    return render (request, 'edit_student.html',{'form':form})

