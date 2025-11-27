from django.shortcuts import render
from academy.models import Course, Student, Trainer


def training_portal_home(request):
    course = Course.objects.all().count()
    student = Student.objects.all().count()
    trainer = Trainer.objects.all().count()

    context = {
        'course_count': course,
        'trainer_count': trainer,
        'student_count': student
    }

    return render(request=request, template_name='academy/home.html', context=context)

