from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    # number = models.IntegerField(unique=True, blank=True) #I added a new field called number to the Student model. This field is an IntegerField and is marked as unique, which means that each student must have a unique number.

    def __str__(self):
        return self.name