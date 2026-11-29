from django.db import models
from django.contrib.auth.models import User


class Bookmark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    url = models.URLField(max_length=2048)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Activity(models.Model):

    ACTION_CHOICES = [
        ('added', 'Added'),
        ('edited', 'Edited'),
        ('deleted', 'Deleted'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    action = models.CharField(
        max_length=10,
        choices=ACTION_CHOICES
    )

    bookmark_title = models.CharField(
        max_length=200
    )

    bookmark_url = models.URLField(
        max_length=2048
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-created_at', '-pk']

    def __str__(self):
        return f'{self.user.username} - {self.action} - {self.bookmark_title}'