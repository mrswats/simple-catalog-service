from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass


class Projecte(models.Model):
    created_by = models.CharField(max_length=300)
    created = models.DateTimeField(auto_now_add=True)
    updated_by = models.CharField(max_length=300)
    updated = models.DateTimeField(auto_now=True)
    deleted_by = models.CharField(max_length=300)
    deleted = models.DateTimeField(blank=True, null=True)
    name = models.CharField(max_length=300)
    url = models.URLField(blank=True, default="")
    status_url = models.URLField(blank=True, default="")
    code_repository_url = models.URLField()
    description = models.TextField(blank=True, default="")

    def __str__(self) -> str:
        return self.name
