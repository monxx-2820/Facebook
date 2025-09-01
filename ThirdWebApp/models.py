from django.db import models

# Create your models here.

class Students(models.Model):
    stu_id=models.IntegerField()
    stu_age=models.IntegerField()
    stu_name=models.CharField(max_length=15)

def __str__(self):
    return self.stu_name
