from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.conf import settings

from .models import Course, Student, Trainer
from .forms import CourseForm, TrainerForm, StudentForm
# Create your views here.


def courses_list(request):
    course_details = Course.objects.all()

    context = {
        'course_details': course_details
    }

    return render(request=request, template_name='academy/course-details.html', context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.view_course', raise_exception=True)
def course_details(request, id):
    course = get_object_or_404(Course, pk=id)

    context = {
        'course_info': course
    }
    return render(request=request, template_name='academy/course-info.html', context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.change_course', raise_exception=True)
def edit_course_details(request, id):
    course = get_object_or_404(Course, pk=id)

    if course and request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)

        if form.is_valid():
            form.save()
            return redirect('course-details')
        else:
            raise Exception("Data validation failed. please provide the correct input.")
        
    course_form = CourseForm(instance=course)
    context = {
        'form': course_form,
        'course': course
    }
    return render(request=request, template_name='academy/edit-course.html', context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.delete_course', raise_exception=True)
def delete_course(request, id):
    course = get_object_or_404(Course, pk=id)

    if request.method == 'POST':
        course.delete()
        return redirect('course-details')

    return render(request, 'academy/delete-course.html', {
        'course': course
    })


def trainers_list(request):
    trainers = Trainer.objects.all()

    context = {
        'trainers': trainers
    }

    return render(request=request, template_name="academy/trainer-details.html", context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.view_trainer', raise_exception=True)
def trainer_info(request, id):
    trainer = get_object_or_404(Trainer, pk=id)

    context = {
        'trainer': trainer
    }
    return render(request=request, template_name='academy/trainer-info.html', context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.change_trainer', raise_exception=True)
def edit_trainer_details(request, id):
    trainer_info = get_object_or_404(Trainer, pk=id)

    if request.method == 'POST':
        form = TrainerForm(request.POST, request.FILES, instance=trainer_info)

        if form.is_valid():
            form.save()
            return redirect('trainer-details')
        else:
            raise Exception("Provided details is not in valid format.")

    form = TrainerForm(instance=trainer_info)
    context = {
        'form': form,
        'trainer_info': trainer_info
    }
    return render(request=request, template_name='academy/edit-trainer.html', context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.delete_trainer', raise_exception=True)
def delete_trainer(request, id):
    trainer = get_object_or_404(Trainer, pk=id)

    if request.method == 'POST':
        trainer.delete()
        return redirect('trainer-details')

    context = {
        'trainer': trainer
    }
    return render(request=request, template_name='academy/delete-trainer.html', context=context)



def students_list(request):
    students = Student.objects.prefetch_related()

    context = {
        'students': students
    }
    return render(request=request, template_name="academy/student-details.html", context=context)


@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.view_student', raise_exception=True)
def student_info(request, id):
    student = get_object_or_404(Student, pk=id)
    context = {
        'student': student
    }
    return render(request=request, template_name='academy/student-info.html', context=context)



@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.edit_student', raise_exception=True)
def edit_student_info(request, id):
    student = get_object_or_404(Student, pk=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student-details')
        else:
            raise Exception("Form data is not in valid format.")
        

    form = StudentForm(instance=student)
    context = {
        'student': student,
        'form': form
    }

    return render(request=request, template_name='academy/edit-student.html', context=context)



@login_required(login_url=settings.LOGIN_URL)
@permission_required('academy.delete_student', raise_exception=True)
def delete_student(request, id):
    student = get_object_or_404(Student, pk=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student-details')

    context = {
        'student': student
    }
    return render(request=request, template_name='academy/delete-student.html', context=context)
