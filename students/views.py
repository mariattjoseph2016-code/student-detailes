from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def index(request):
    students = Student.objects.all()
    return render(request, 'index.html', {'students': students})


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        course = request.POST.get('course', '').strip()
        marks = request.POST.get('marks', '0').strip()

        Student.objects.create(
            name=name,
            email=email,
            course=course,
            marks=int(marks or 0)
        )
        return redirect('student_list')

    return render(request, 'add.html')


def update_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        student.name = request.POST.get('name', student.name).strip()
        student.email = request.POST.get('email', student.email).strip()
        student.course = request.POST.get('course', student.course).strip()
        marks = request.POST.get('marks', student.marks)

        student.marks = int(marks or student.marks)
        student.save()
        return redirect('student_list')

    return render(request, 'edit.html', {'student': student})


def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'delete_confirm.html', {'student': student})