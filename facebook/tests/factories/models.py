

from django.utils import timezone

import factory
from docutils.parsers.rst.directives import choice
from factory import LazyFunction,Sequence,Faker

from facebook.build.serializers.definitions import Post
from facebook.models.UserModel import User
from facebook.models.CommentModel import Comment
from facebook.models.PostModel import Post
from facebook.models.ReactionModel import Reactions

class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    id=Sequence(lambda n: n+1)
    name=factory.Faker('name')
    profile_pic=LazyFunction(lambda: "apoorva_pic")

class PostFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Post

    id=Sequence(lambda n: n+1)
    content=Sequence(lambda n: f"content{n}")
    posted_at=LazyFunction(timezone.now)
    posted_by=factory.SubFactory(UserFactory)

class CommentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Comment

    id=Sequence(lambda n: n+1)
    content=Faker("sentence", nb_words=100)
    commented_at=LazyFunction(timezone.now)
    commented_by=factory.SubFactory(UserFactory)
    post=factory.SubFactory(PostFactory)
    parent_comment=None

class ReactionFactory(factory.django.DjangoModelFactory):
    class Meta:
        model=Reactions

    id=Sequence(lambda n: n+1)

    reaction=Faker("random_element",elements=[choice[0] for choice in Reactions.reaction_choices])
    reacted_at=LazyFunction(timezone.now)
    reacted_by=factory.SubFactory(UserFactory)
    post=factory.SubFactory(PostFactory)
    comment= None


