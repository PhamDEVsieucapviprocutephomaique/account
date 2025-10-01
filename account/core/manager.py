from django.contrib.auth.models import BaseUserManager
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

class UserManager(BaseUserManager):
    
    def create_user(self,username,password,**extra_fields):

        user=self.model(user=username,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    


