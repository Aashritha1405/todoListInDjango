from django.db import models

class MyUser(models.Model):
    name=models.CharField()
    age=models.IntegerField()
    password=models.CharField(max_length=20)

