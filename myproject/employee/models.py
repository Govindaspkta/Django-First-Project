from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name=models.CharField(max_length=120)
    last_name=models.CharField(max_length=120)
    photo =models.ImageField(upload_to='images')
    designation=models.CharField(max_length=120)
    email_address=models.EmailField(max_length=120,unique=True)
    #blank = True means optional
    phone_number=models.CharField(max_length=10,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.first_name