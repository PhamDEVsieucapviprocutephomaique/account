from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser


class Account(AbstractUser):
    phone = models.CharField(max_length=15,blank=True,null=True)


    def __str__(self):
        return self.username
    
class Profile(models.Model):
    user=models.OneToOneField(Account, on_delete =models.CASCADE, related_name='profile' )
    ingame=models.CharField(max_length=10)
    animation=models.BooleanField(default=False)
    music=models.BooleanField(default=False)

    def __str__(self):
        return f"Profile of {self.user.username}"