from django.db import models

# Create your models here.
class Users(models.Model):
    User_Phno = models.CharField(primary_key=True,max_length=10)
    Password = models.CharField(max_length=10)
class Operators(models.Model):
    Operator_Id = models.IntegerField(primary_key=True)
    Opr_Name = models.CharField(max_length=10)
    Password = models.CharField(max_length=10)
    Confirm_Password = models.CharField(max_length=10)

class Medicine(models.Model):
    Medicine_Id = models.IntegerField(primary_key=True)
    Med_Name = models.CharField(max_length=20)
    Cost = models.DecimalField(max_digits=10,decimal_places=2)
    Availability = models.IntegerField()