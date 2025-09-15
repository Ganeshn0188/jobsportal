from django.db import models

# Create your models here.
from re import T
from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class StudentUser(models.Model):
    User=models.ForeignKey(User,on_delete=models.CASCADE)
    mobile=models.CharField(max_length=32,null=True)

    image=models.FileField(null=True)
    gender=models.CharField(max_length=10,null=True)
    type=models.CharField(max_length=15,null=True)

    def _str_(self):
        return self.user.username
        


class Recruiter(models.Model):
    User=models.ForeignKey(User,on_delete=models.CASCADE)
    mobile=models.CharField(max_length=32,null=True)
    image=models.FileField(null=True)
    gender=models.CharField(max_length=10,null=True)
    company=models.CharField(max_length=64,null=True)
    type=models.CharField(max_length=15,null=True)
    status=models.CharField(max_length=20,null=True)


    def _str_(self):
        return self.Userser.username
    
    