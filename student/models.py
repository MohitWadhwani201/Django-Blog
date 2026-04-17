from django.db import models
from django.utils import timezone


class User(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField()

    password = models.CharField(max_length=100)

    # Profile fields
    contactdetail = models.CharField(max_length=15)
    city = models.CharField(max_length=70)
    state = models.CharField(max_length=20)
    roll = models.IntegerField()

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.username
    
class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author_name = models.CharField(max_length=100)
    video = models.FileField(upload_to='blog_videos/', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title