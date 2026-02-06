from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length = 150)
    content = models.TextField()
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = 'posts')
    created_at = models.DateTimeField(auto_now_add = True)
    update_at = models.DateTimeField(auto_now = True)
    def __str__(self):
        return self.title
    
