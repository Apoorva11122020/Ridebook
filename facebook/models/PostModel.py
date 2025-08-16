from django.db import models
from django.utils import timezone
from .UserModel import User  # Import your custom User model here

class Post(models.Model):
    content = models.TextField(max_length=1000)
    posted_at = models.DateTimeField(default=timezone.now)
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Post by {self.posted_by.name} at {self.posted_at}"

