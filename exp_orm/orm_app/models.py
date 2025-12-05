from django.db import models
class Student(models.Model):
    student_name = models.CharField(max_length=20)
    age = models.IntegerField()
    dob = models.DateField()
    reg_no = models.IntegerField()
    dept = models.CharField(max_length=20)

    def __str__(self):
        return self.student_name
