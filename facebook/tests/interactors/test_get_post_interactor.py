

import pytest


from unittest.mock import create_autospec

from facebook.exceptions.custom_exceptions import InvalidPostId
from facebook.tests.factories.storage_dtos import PostDetailsDTOFactory, UserDTOFactory, PostDTOFactory, \
    ReactionDTOFactory, CommentNewDTOFactory


# class CommentNewDTDTOFactory:
#     pass


class TestGetPostInteractor:
    @pytest.fixture
    def post_storage(self):
        from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
        return create_autospec(PostStorageInterface)

    @pytest.fixture
    def comment_storage(self):
        from facebook.interactors.storage_interfaces.comment_storage_interface import CommentStorageInterface
        return create_autospec(CommentStorageInterface)

    @pytest.fixture
    def reaction_storage(self):
        from facebook.interactors.storage_interfaces.reaction_storage_interface import ReactionStorageInterface
        return create_autospec(ReactionStorageInterface)

    @pytest.fixture
    def user_storage(self):
        from facebook.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
        return create_autospec(UserStorageInterface)

    @pytest.fixture
    def presenter(self):
        from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
        return create_autospec(GetPostPresenterInterface)

    @pytest.fixture
    def interactor(self, post_storage, reaction_storage, comment_storage, user_storage):
        from facebook.interactors.get_post_interactor import GetPostInteractor
        return GetPostInteractor(
            post_storage=post_storage,
            reaction_storage=reaction_storage,
            comment_storage=comment_storage,
            user_storage=user_storage
        )

    @pytest.mark.django_db
    def test_should_return_dto_when_post_exists(self,interactor, post_storage, user_storage, reaction_storage, comment_storage, presenter):
        # arrange
        post_id=1234
        post_dto = PostDTOFactory(id=post_id)
        user_dto = UserDTOFactory()
        post_reactions = ReactionDTOFactory()
        comment_reactions = ReactionDTOFactory()
        comment_dto = CommentNewDTOFactory()
        comments = [comment_dto]
        replies = []

        expected_response = PostDetailsDTOFactory(
            post_id=post_dto.id,
            posted_by_user_id=post_dto.posted_by,
            posted_by_name=user_dto.name,
            posted_by_profile_pic=user_dto.profile_pic,
            posted_at=post_dto.posted_at,
            post_content=post_dto.content,
            reactions=post_reactions,
            comments=comments,
            comment_count=len(comments)
        )


        post_storage.fetch_post.return_value = post_dto
        user_storage.fetch_user_details.return_value = user_dto
        reaction_storage.fetch_post_reactions.return_value = post_reactions
        reaction_storage.fetch_comment_reactions.return_value = comment_reactions
        comment_storage.fetch_post_comments.return_value = comments
        comment_storage.fetch_comment_replies.return_value = replies

        presenter.get_post_details_response.return_value = expected_response

        # Act
        actual_response = interactor.get_post_wrapper(post_id=post_id, presenter=presenter)

        # Assert
        assert actual_response == expected_response
        presenter.get_post_details_response.assert_called_once()


    @pytest.fixture
    def test_should_return_invalid_post_response_when_post_does_not_exist(self, interactor, post_storage, presenter):
        post_id = 999
        post_storage.fetch_post.side_effect = InvalidPostId()

        expected_response = 22
        presenter.get_invalid_post_id_response.return_value = expected_response

        # Act
        response = interactor.get_post_wrapper(post_id=post_id, presenter=presenter)

        # Assert
        presenter.get_invalid_post_id_response.assert_called_once()
        assert response == expected_response





































































# import pytest
# from datetime import datetime
# from django.utils import timezone
# from unittest.mock import Mock
#
# from facebook.tests.factories.storage_dtos import (
#     PostDTOFactory,
#     UserDTOFactory,
#     ReactionDTOFactory
# )
# from facebook.interactors.get_post_interactor import GetPostInteractor
# from facebook.exceptions.custom_exceptions import InvalidPostDataException
# from facebook.interactors.dtos.post_details_dto import PostDetailsDTO
#
# @pytest.fixture
# def fixed_dt():
#     return datetime(2025, 8, 1, 12, 0, tzinfo=timezone.get_default_timezone())
#
# def test_get_post_details_happy_path_with_factories(fixed_dt):
#     post_id   = 101
#     posted_id = 42
#
#     # Arrange
#     fake_post = PostDTOFactory.build(
#         id=post_id,
#         content="Hello from Factory",
#         posted_at=fixed_dt,
#         posted_by=posted_id,
#     )
#     fake_user = UserDTOFactory(
#         name="FactoryUser",
#         profile_pic="http://factory/avatar.png",
#     )
#
#     fake_post_reactions    = ReactionDTOFactory(
#         count=3,
#         types=["Like", "Like", "Love"],
#     )
#     fake_comment_reactions = ReactionDTOFactory(
#         count=0,
#         types=[],
#     )
#     fake_comments = []
#     fake_replies  = []
#     # post_storage = Mock()
#     # post_storage.fetch_post.return_value = fake_post
#     post_storage     = Mock(fetch_post=Mock(return_value=fake_post))
#     user_storage     = Mock(fetch_user_details=Mock(return_value=fake_user))
#     reaction_storage = Mock(
#         fetch_post_reactions=Mock(return_value=fake_post_reactions),
#         fetch_comment_reactions=Mock(return_value=fake_comment_reactions),
#     )
#     comment_storage  = Mock(
#         fetch_post_comments=Mock(return_value=fake_comments),
#         fetch_comment_replies=Mock(return_value=fake_replies),
#     )
#     presenter= Mock(get_post_details_response=Mock(return_value="FACTORY_JSON"))
#
#     interactor = GetPostInteractor(
#         post_storage=post_storage,
#         reaction_storage=reaction_storage,
#         comment_storage=comment_storage,
#         user_storage=user_storage,
#         presenter=presenter,
#     )
#
#     # Act
#     result = interactor.get_post_details(post_id)
#
#     # Assert
#     assert result == "FACTORY_JSON"
#
#     post_storage.fetch_post.assert_called_once_with(post_id)
#     user_storage.fetch_user_details.assert_called_once_with(posted_id)
#     reaction_storage.fetch_post_reactions.assert_called_once_with(post_id)
#     reaction_storage.fetch_comment_reactions.assert_called_once_with(post_id)
#     comment_storage.fetch_post_comments.assert_called_once_with(post_id)
#     comment_storage.fetch_comment_replies.assert_called_once_with(post_id)
#
#     presenter.get_post_details_response.assert_called_once()
#     (passed_dto,) = presenter.get_post_details_response.call_args[0]
#     assert isinstance(passed_dto, PostDetailsDTO)
#
#
#     assert passed_dto.post_id               == fake_post.id
#     assert passed_dto.posted_by_user_id     == fake_post.posted_by
#     assert passed_dto.posted_by_name        == fake_user.name
#     assert passed_dto.posted_by_profile_pic == fake_user.profile_pic
#     assert passed_dto.posted_at             == fake_post.posted_at
#     assert passed_dto.post_content          == fake_post.content
#
#
#     assert set(passed_dto.reactions.types)  == {"Like", "Love"}
#     assert passed_dto.reactions.count       == 3
#
#
#     assert passed_dto.comments              == []
#     assert passed_dto.comment_count         == 0
#
# def test_get_post_details_propagates_error():
#     post_id = 999
#
#     post_storage = Mock(
#         fetch_post=Mock(side_effect=InvalidPostDataException(f"Post {post_id} not found"))
#     )
#     dummy = Mock()
#     interactor = GetPostInteractor(
#         post_storage=post_storage,
#         reaction_storage=dummy,
#         comment_storage=dummy,
#         user_storage=dummy,
#         presenter=dummy,
#     )
#
#     with pytest.raises(InvalidPostDataException) as exc:
#         interactor.get_post_details(post_id)
#
#     assert str(exc.value) == f"Post {post_id} not found"
