from django.db import models
from django.contrib.auth.models import AbstractUser

# Usesr model extending AbstractUser for future customization
class CustomUser(AbstractUser):
    score = models.IntegerField(default=0)

    def __str__(self):  
        return self.username
