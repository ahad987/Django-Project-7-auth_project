from django.db import models

from django.contrib.auth.models import AbstractUser

class AuthUserInfoModel(AbstractUser):
    USER_TYPES = [
        ('tec', 'Teacher'),
        ('std', 'Student'),
    ]
    user_type = models.CharField(choices=USER_TYPES, max_length=20)

    def __str__(self):
        return f'{self.username}'