from django.db import models

# Create your models here.


class Course(models.Model):
    course_name = models.CharField(max_length=50)
    description = models.TextField(max_length=500, blank=True)
    duration = models.PositiveIntegerField()
    course_image = models.ImageField(upload_to="course_image", blank=True, null=True)

    def __str__(self):
        return self.course_name
    
EXPERTISE_CHOICE = (
    ('python', 'Python'),
    ('django', 'Django'),
    ('data_science', 'Data Science'),
)

class Trainer(models.Model):
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=25)
    email = models.EmailField(max_length=100, unique=True)
    expertise = models.CharField(choices=EXPERTISE_CHOICE, )
    trainer_photo = models.ImageField(upload_to='trainer_photos', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=25)
    email = models.EmailField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)
    enrolled_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    trainer = models.ForeignKey(Trainer, on_delete=models.PROTECT)

    def __str__(self):
        return self.first_name
