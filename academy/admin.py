from django.contrib import admin

# custom models
from .models import Student, Course, Trainer

# Register your models here.

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = [
        'course_image', 'course_name', 'duration'
    ]


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = [
        'trainer_photo', 'full_name', 'email', 'expertise'
    ]
    list_display_links = ['full_name', 'email']
    list_editable = ['expertise']

    list_filter = ['email', 'expertise']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = [
        'first_name', 'last_name', 'email'
    ]
    
    list_display_links = ['first_name', 'last_name', 'email']

    list_filter = ['last_name', 'email']
    search_fields = ['email']
