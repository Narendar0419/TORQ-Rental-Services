from django.db import models

class bike(models.Model):
    brand=models.CharField(max_length=200)
    bike_name=models.CharField(max_length=200)
    bike_num=models.CharField(max_length=200)
    model=models.IntegerField()
    rent_per_day=models.IntegerField()