from django.db import models
from facebook.models.UserModel import User
from facebook.models.PostModel import Post
from django.utils import timezone

class Comment(models.Model):
    content = models.TextField(max_length=1000)
    commented_at = models.DateTimeField(default=timezone.now())
    commented_by = models.ForeignKey(User,on_delete=models.CASCADE)
    post = models.ForeignKey(Post,on_delete=models.CASCADE,null=True,blank=True)
    parent_comment = models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True)