from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField()
    age=models.IntegerField()
    rollNo=models.IntegerField()
    subject=models.CharField(max_length=30)
    addr=models.CharField(max_length=50)

    def __str__(self):
        return self.name