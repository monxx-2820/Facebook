from django.db import models

# Create your models here.
class StudentRegister(models.Model):
    username=models.CharField(max_length=15)
    password=models.CharField(max_length=10)
    email=models.EmailField()
    address=models.CharField(max_length=50)

    def __str__(self):
        return self.username

