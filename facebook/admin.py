# your django admin
from django.contrib import admin

from facebook.models.UserModel import User
from facebook.models.PostModel import Post
from facebook.models.CommentModel import Comment
from facebook.models.ReactionModel import Reactions

admin.site.register(User)
admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Reactions)

