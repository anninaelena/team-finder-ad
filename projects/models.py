from django.db import models
from django.contrib.auth import get_user_model
from users.models import Skill

User = get_user_model()

class Project(models.Model):
    STATUS_CHOICES = (
        ('open', 'Открытый'),
        ('closed', 'Закрытый'),
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='open')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    participants = models.ManyToManyField(User, blank=True, related_name='participated_projects')
    skills = models.ManyToManyField(Skill, blank=True, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='favorited_by')

    class Meta:
        unique_together = ('user', 'project')

    def __str__(self):
        return f'{self.user.username} -> {self.project.name}'