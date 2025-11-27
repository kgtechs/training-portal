from django.urls import path
from . import views

urlpatterns = [
    # Course urls
    path('courses/', views.courses_list, name='course-details'),
    path('course_info/<int:id>/', views.course_details, name='course-info'),
    path('edit_course/<int:id>/', views.edit_course_details, name='edit-course'),
    path('delete_course/<int:id>/', views.delete_course, name='delete-course'),

    # Trainer urls
    path('trainers/', views.trainers_list, name='trainer-details'),
    path('trainer_info/<int:id>/', views.trainer_info, name='trainer-info'),
    path('edit_trainer_details/<int:id>/', views.edit_trainer_details, name='edit-trainer'),
    path('delete_trainer/<int:id>/', views.delete_trainer, name='delete-trainer'),
    
    # Student urls
    path('students/', views.students_list, name='student-details'),
    path('student_info/<int:id>/', views.student_info, name='student-info'),
    path('edit_student_details/<int:id>/', views.edit_student_info, name='edit-student'),
    path('delete_student/<int:id>/', views.delete_student, name='delete-student'),    
]
