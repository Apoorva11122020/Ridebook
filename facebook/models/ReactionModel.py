from django.db import models
from facebook.models.UserModel import User
from facebook.models.PostModel import Post
from facebook.models.CommentModel import Comment
from django.utils import timezone

class Reactions(models.Model):
    reaction_choices=[
        ('Wow','WOW'),
        ('Lit','LIT'),
        ('Love','LOVE'),
        ('Haha','HAHA'),
        ('Thumbs-up','THUMBS-UP'),
        ('Thumbs-down','THUMBS-DOWN'),
        ('Angry','ANGRY'),
        ('Sad','SAD'),
    ]
    reaction = models.CharField(max_length=100,choices=reaction_choices)
    reacted_at=models.DateTimeField(default=timezone.now())
    reacted_by=models.ForeignKey(User,on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE,null=True,blank=True)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,null=True,blank=True)