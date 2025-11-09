from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    enrolled = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    descvription = models.TextField()
    start_date = models.DateField()

    def __str__(self):
        return self.description


class Teacher(models.Model):
    hire_time = models.TimeField()
    salaary = models.DecimalField(max_digits=8, decimal_places=2)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email
