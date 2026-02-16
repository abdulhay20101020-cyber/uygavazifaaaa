from django.shortcuts import render

from django.shortcuts import render, get_object_or_404
from .models import Course, Student

def home(request):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses': courses,
        'students': students
    }

    return render(request, 'home.html', context)


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    students = Student.objects.filter(course=course)

    context = {
        'course': course,
        'studens': students
    }

    return render(request, 'course_detail.html')




def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    context = {
        'student': student
    }


    return render(request, 'student_detail.html', context)


def course_detail(request, course_id):
    course = Course.objects.get(id=course_id)
    students = Student.objects.filter(course=course)

    return render(request, 'course_detail.html', {'course': course, 'students': students})




def student_detail(request, student_id):
    student = Student.objects.get(id=student_id)

    return render(request, 'student_detail.html', {'student': student})
