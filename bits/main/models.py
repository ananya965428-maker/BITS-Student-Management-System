from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    course = models.CharField(max_length=50)
    total_fees = models.IntegerField()
    paid_fees = models.IntegerField()
    date = models.DateField(auto_now_add=True) # Month/Year filter ke liye

    def __str__(self):
        return self.name
# Create your models here.
