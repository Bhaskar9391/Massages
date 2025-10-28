from django.db import models

# Create your models here.
class student(models.Model):
    F_name = models.CharField()
    L_name = models.CharField()
    Email = models.EmailField( max_length=254)
    Ph_no = models.IntegerField()

