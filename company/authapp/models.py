from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    phonenumber=models.CharField(max_length=10)
    description=models.TextField()

    def __str__(self):
        return self.email
    
from django.db import models
from django.contrib.auth.models import User

class Enrollment(models.Model):
    # Link enrollment to user
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    Fullname = models.CharField(max_length=50)
    Email = models.EmailField()
    Gender = models.CharField(max_length=25)
    Phonenumber = models.CharField(max_length=10)
    DOB = models.CharField(max_length=50)


    SelectMembershipplan = models.CharField(max_length=60)
    SelectTrainer = models.CharField(max_length=55)
    Reference = models.CharField(max_length=55, blank=True, null=True)
    Address = models.TextField()

    paymentstatus = models.CharField(max_length=55, blank=True, null=True, default="Pending")
    price = models.IntegerField(blank=True, null=True)
    DueDate = models.DateTimeField(blank=True, null=True)
    timeStamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.Fullname} - {self.SelectMembershipplan}"

    
class Trainer(models.Model):
    name=models.CharField(max_length=55)
    gender=models.CharField(max_length=25)
    phone=models.CharField(max_length=25)
    salary=models.IntegerField(max_length=25)
    timeStamp=models.DateTimeField(auto_now_add=True,blank=True)

    def __str__(self):
        return self.name
    
class MembershipPlan(models.Model):
    plan=models.CharField(max_length=30)
    price=models.IntegerField(max_length=55)

    def __int__(self):
        return self.id
    
class Gallery(models.Model):
    title=models.CharField(max_length=50)
    img=models.ImageField(upload_to='gallery')
    timeStamp=models.DateTimeField(auto_now_add=True,blank=True)

    def __int__(self):
        return self.id

class Notification(models.Model):
    title=models.CharField(max_length=100)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    is_read=models.BooleanField(default=False)
    created_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return self.title