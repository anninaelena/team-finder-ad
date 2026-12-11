from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Skill(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    skills = models.ManyToManyField(Skill, blank=True, related_name='profiles')

    def __str__(self):
        return f'Профиль {self.user.username}'