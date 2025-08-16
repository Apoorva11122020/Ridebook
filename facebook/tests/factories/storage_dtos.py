
from django.utils import timezone

import factory
from docutils.parsers.rst.directives import choice
from factory import LazyFunction, Sequence, Faker, SubFactory, LazyAttribute,List

from facebook.interactors.dtos.post_dto import PostDTO
from facebook.interactors.dtos.post_details_dto import PostDetailsDTO, CommentDTO, CommentNewDTO, ReactionDTO, \
    CommentReplyDTO, PostDetailsCommentDTO
from facebook.interactors.dtos.user_dto import UserDTO

class PostDTOFactory(factory.Factory):
    class Meta:
        model = PostDTO

    content=factory.Faker('sentence')
    posted_at=factory.Faker('date')
    posted_by=factory.Sequence(lambda n: n+1)
    id=factory.Sequence(lambda n: n+1)

class UserDTOFactory(factory.Factory):
    class Meta:
        model = UserDTO

    name=factory.Faker('name')
    profile_pic=Faker('url')

class ReactionDTOFactory(factory.Factory):
    class Meta:
        model = ReactionDTO

    count = factory.Faker('random_int', min=0, max=10)
    types=[]

class CommentNewDTOFactory(factory.Factory):
    class Meta:
        model = CommentNewDTO

    comment_id=factory.Sequence(lambda n: n+1)
    content=Faker('sentence', nb_words=100)
    commented_at=factory.Faker('date')
    commented_by=factory.Faker('user_name')
    post = factory.Sequence(lambda n: n + 1)
    parent_comment=None

class CommentDTOFactory(factory.Factory):
    class Meta:
        model = CommentDTO

    comment_id            = Sequence(lambda n: n + 1)
    commenter_user_id     = Sequence(lambda n: n + 1)
    commenter_name        = Faker('name')
    commenter_profile_pic = Faker('url')             # ← changed
    commented_at          = LazyFunction(timezone.now)  # ← fixed
    comment_content       = Faker('sentence', nb_words=10)
    reactions             = SubFactory(ReactionDTOFactory)
    replies_count         = Sequence(lambda n: 0)
    replies               = LazyAttribute(lambda _: [])

class PostDetailsDTOFactory(factory.Factory):
    class Meta:
        model = PostDetailsDTO

    post_id=factory.Sequence(lambda n: n+1)
    posted_by_user_id=factory.Sequence(lambda n: n+1)
    posted_by_name=factory.Faker('name')
    posted_by_profile_pic=Faker('url')
    posted_at=Faker('date_time')
    post_content=Faker('sentence', nb_words=10)
    reactions=SubFactory(ReactionDTOFactory)
    comments=[]
    comment_count=0

class CommentReplyDTOFactory(factory.Factory):
    class Meta:
        model = CommentReplyDTO

    comment_id = Sequence(lambda n: n + 1)
    commenter_user_id = Sequence(lambda n: n + 1)
    commenter_name = Faker('name')
    commenter_profile_pic = Faker('url')  # ← changed
    commented_at = LazyFunction(timezone.now)  # ← fixed
    comment_content = Faker('sentence', nb_words=10)
    replies_count = Sequence(lambda n: 0)
    replies = LazyAttribute(lambda _: [])

class PostDetailsCommentDTOFactory(factory.Factory):
    class Meta:
        model = PostDetailsCommentDTO

    post_id = factory.Sequence(lambda n: n + 1)
    posted_by_user_id = factory.Sequence(lambda n: n + 1)
    posted_by_name = factory.Faker('name')
    posted_by_profile_pic = Faker('url')
    posted_at = Faker('date_time')
    comment_content = Faker('sentence', nb_words=10)
    comments = []
    comment_count = 0














