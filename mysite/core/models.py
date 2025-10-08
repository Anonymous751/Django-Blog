

from django.db import models
from django.contrib.auth.models import AbstractUser, User
from django.conf import settings
from django.db import models
from django.conf import settings

class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name




class Task(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # links to the current user model (custom or default)
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=10000)
    created_At = models.DateTimeField(auto_now_add=True)  # snake_case is best practice
    completed = models.BooleanField(default=False)
    tags = models.ManyToManyField(Tag, blank=True, related_name="tasks")
        
    def __str__(self):
        return f"{self.title} - {self.user}"




# Create your models here.
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    profile_picture = models.ImageField(upload_to="profile_pics", default="default.png", blank=True, null=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return self.username
    
    
    
    
class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-created_at"]
        
    def __str__(self):
        return f"{self.user.username} on {self.user.title}"
    
    
class Like(models.Model):
    task= models.ForeignKey(Task, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ("task", "user")
        
    def __str__(self):
        return f"{self.user.username} liked {self.task.title}"