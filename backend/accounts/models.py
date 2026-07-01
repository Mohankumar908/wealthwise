from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model.

    We inherit Django's AbstractUser so we keep all the
    built-in authentication features while allowing us
    to add new fields later.
    """

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        return self.username