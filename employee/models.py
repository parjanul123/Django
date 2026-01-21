from django.db import models
from manager.models import Manager

gender_options = [
    ('male', 'Male'),
    ('female', 'Female'),
]

class Employee(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    age= models.IntegerField()
    email = models.EmailField(max_length=50)
    position = models.CharField(max_length=50)
    hire_date = models.DateField()
    salary = models.DecimalField(max_digits=7, decimal_places=2)
    gender = models.CharField(choices=gender_options, max_length=6)
    manager=models.ForeignKey('manager.Manager', on_delete=models.CASCADE, null=True, blank=True)
    
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
