import pytest


from unittest.mock import create_autospec

from facebook.interactors.get_comment_replies_interactor import GetCommentRepliesInteractor
from facebook.tests.factories.storage_dtos import PostDTOFactory, UserDTOFactory, CommentNewDTOFactory, \
    PostDetailsCommentDTOFactory


class TestCommentRepliesInteractor:
    @pytest.fixture
    def post_storage(self):
        from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
        return create_autospec(PostStorageInterface)

    @pytest.fixture
    def comment_storage(self):
        from facebook.interactors.storage_interfaces.comment_storage_interface import CommentStorageInterface
        return create_autospec(CommentStorageInterface)


    @pytest.fixture
    def user_storage(self):
        from facebook.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
        return create_autospec(UserStorageInterface)

    @pytest.fixture
    def presenter(self):
        from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
        return create_autospec(GetPostPresenterInterface)

    @pytest.fixture
    def interactor(self, post_storage, comment_storage, user_storage):
        return GetCommentRepliesInteractor(
            post_storage=post_storage,
            comment_storage=comment_storage,
            user_storage=user_storage
        )

    @pytest.mark.django_db
    def test_should_return_dto_when_post_exists(self,interactor, post_storage, user_storage, comment_storage, presenter):
        # arrange
        post_id=1234
        post_dto = PostDTOFactory(id=post_id)
        comment_dto = CommentNewDTOFactory()
        user_dto = UserDTOFactory()

        comments = [comment_dto]
        replies = []

        expected_response = PostDetailsCommentDTOFactory(
            post_id=post_dto.id,
            posted_by_user_id=post_dto.posted_by,
            posted_by_name=user_dto.name,
            posted_by_profile_pic=user_dto.profile_pic,
            posted_at=post_dto.posted_at,
            comment_content=post_dto.content,
            comments=comments,
            comment_count=len(comments)
        )

        user_storage.fetch_user_details.return_value = user_dto
        post_storage.fetch_post.return_value = post_dto
        comment_storage.fetch_post_comments.return_value = comments
        comment_storage.fetch_comment_replies.return_value = replies

        presenter.get_post_comments_replies_response.return_value = expected_response

        # Act
        actual_response = interactor.get_post_wrapper(post_id=post_id, presenter=presenter)

        # Assert
        assert actual_response == expected_response
        presenter.get_post_comments_replies_response.assert_called_once()
