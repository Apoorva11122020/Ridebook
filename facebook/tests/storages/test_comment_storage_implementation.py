import pytest
from datetime import datetime

from dill.pointers import parent
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist

from facebook.tests.factories.models import UserFactory,PostFactory,CommentFactory
from facebook.tests.factories.storage_dtos import CommentNewDTOFactory
from facebook.storages.comment_storage_implementation import CommentStorageImplementation
from facebook.tests.presenters.test_get_post_presenter import fixed_dt


@pytest.mark.django_db
class TestCommentStorageImplementation:
    @pytest.fixture
    def comment_storage(self):
        return CommentStorageImplementation()


    def test_fetch_post_comments_empty(self,comment_storage):

        post = PostFactory()
        expected_response = []
        # Act
        actual = comment_storage.fetch_post_comments(post.id)

        # Assert
        assert actual == expected_response

    def test_fetch_post_comments_only_top_level(self,comment_storage):
        # Arrange
        user1 = UserFactory()
        user2 = UserFactory()
        user3 = UserFactory()
        post_details = PostFactory()


        c1 = CommentFactory(
            content="Top1",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user1,
            post=post_details,
            parent_comment=None
        )
        c2 = CommentFactory(
            content="Top2",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user2,
            post=post_details,
            parent_comment=None
        )

        CommentFactory(
            content="Reply",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user3,
            post=post_details,
            parent_comment=c1
        )

        other_post = PostFactory()
        CommentFactory(
            content="Other",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user2,
            post=other_post,
            parent_comment=None
        )


        expected_response = [
            CommentNewDTOFactory(
                comment_id=c1.id,
                content=c1.content,
                commented_at=c1.commented_at,
                commented_by=c1.commented_by,
                post=c1.post,
                parent_comment=None
            ),
            CommentNewDTOFactory(
                comment_id=c2.id,
                content=c2.content,
                commented_at=c2.commented_at,
                commented_by=c2.commented_by,
                post=c2.post,
                parent_comment=None
            ),
        ]

        # Act
        actual = comment_storage.fetch_post_comments(post_details.id)

        # Assert

        assert len(actual) == len(expected_response)
        for i in range(len(expected_response)):
            exp = expected_response[i]
            act = actual[i]

            print("Expected ID:", exp.comment_id)
            print("Actual ID:", act.comment_id)
            assert act.comment_id == exp.comment_id
            assert act.content == exp.content
            assert act.commented_at == exp.commented_at
            assert act.commented_by == exp.commented_by.id
            assert act.post == exp.post.id
            assert act.parent_comment == exp.parent_comment

    def test_fetch_comment_replies_empty(self,comment_storage):
        # Arrange

        p=CommentFactory()

        expected = []

        # Act
        actual = comment_storage.fetch_comment_replies(p.id)

        # Assert
        assert actual == expected



    def test_fetch_comment_replies_only_direct(self,comment_storage):
        # Arrange
        user   = UserFactory()
        user1   = UserFactory()
        post   = PostFactory()
        p = CommentFactory(
            content="Parent",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user,
            post=post,
            parent_comment=None
        )


        r1 = CommentFactory(
            content="Reply1",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user,
            post=post,
            parent_comment=p
        )
        r2 = CommentFactory(
            content="Reply2",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user1,
            post=post,
            parent_comment=p
        )

        other_parent = CommentFactory(
            commented_at=datetime(2025, 8, 1, 12, 0),
        )
        CommentFactory(
            content="Wrong",
            commented_at=datetime(2025, 8, 1, 12, 0),
            commented_by=user,
            post=post,
            parent_comment=other_parent
        )

        expected = [
            CommentNewDTOFactory.build(
                comment_id=r1.id,
                content=r1.content,
                commented_at=r1.commented_at,
                commented_by=r1.commented_by.id,
                post=r1.post.id,
                parent_comment=r1.parent_comment.id
            ),
            CommentNewDTOFactory.build(
                comment_id=r2.id,
                content=r2.content,
                commented_at=r2.commented_at,
                commented_by=r2.commented_by.id,
                post=r2.post.id,
                parent_comment=r2.parent_comment.id
            ),
        ]

        # Act
        actual = comment_storage.fetch_comment_replies(p.id)

        # Assert
        assert len(actual) == len(expected)
        for exp, act in zip(expected, actual):
            assert type(act) is type(exp)
            assert act.comment_id      == exp.comment_id
            assert act.content         == exp.content
            assert act.commented_at    == exp.commented_at
            assert act.commented_by    == exp.commented_by
            assert act.post            == exp.post
            assert act.parent_comment  == exp.parent_comment
