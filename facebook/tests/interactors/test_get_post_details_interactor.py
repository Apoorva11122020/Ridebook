from unittest.mock import create_autospec

import pytest

from facebook.exceptions.custom_exceptions import InvalidPostId
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from  facebook.tests.factories.storage_dtos import  PostDTOFactory

class TestGetPostDetailsInteractor:

    @pytest.fixture
    def post_storage(self):
        from facebook.interactors.\
            storage_interfaces.post_storage_interface import PostStorageInterface
        return create_autospec(PostStorageInterface)

    @pytest.fixture
    def presenter(self ):
        from facebook.interactors.presenter_interfaces.\
            get_post_presenter_interface import GetPostPresenterInterface
        return create_autospec(GetPostPresenterInterface)

    @pytest.fixture
    def interactor(self, post_storage):
        from facebook.interactors.get_post_details_interactor import GetPostDetailsInteractor
        return GetPostDetailsInteractor(post_storage)


    def test_get_post_details_success_response(self, interactor, presenter,post_storage):


        #Arrange
        post_id=1234
        expected_response="success"


        # user_data=UserDTOFactory()
        #
        # post_data=

        post_storage.fetch_post.return_value=PostDTOFactory()
        presenter.get_post_details_response.return_value=expected_response

        #Act
        response = interactor.get_post_details_wrapper(post_id,presenter)


        #Assert
        assert response==expected_response
        post_storage.fetch_post.assert_called_once_with(post_id)


    def test_get_post_details_invalid_post_id_response(self, interactor, presenter,post_storage):
        post_id=1234
        expected_response="invalid post id"

        post_storage.fetch_post.side_effect=InvalidPostId
        presenter.get_invalid_post_id_response.return_value=expected_response

        #Act
        response=interactor.get_post_details_wrapper(post_id,presenter)

        assert response==expected_response
        presenter.get_invalid_post_id_response.assert_called_once()



    # def test_get_post_details(self):
    #
    #
    #     post_details=PostDTOFactory()
    #     user_id=post_details.posted_by
    #
    #     user_details=Userfactory()
    #
    #
    #     comments_dto=[CommentDTOFactory() for x in range(1,5) ]
    #
    #
    #
    #     expected_respone=PostDetailsDTO(
    #         post_id=post.id,
    #         posted_by_user_id=post.posted_by,
    #         posted_by_name=user_details.name,
    #         posted_by_profile_pic=user_details.profile_pic,
    #         posted_at=post.posted_at,
    #         post_content=post.content,
    #         reactions=post_reactions_dto,
    #         comments=comments_dto,
    #         comment_count=len(comments_dto)
    #     )
    #
    #     post_id=post_details.id
    #
    #
    #
    #     post_storage.fetch-details.return_value=post_details
    #     user_storage.get_user_details.return_value=UserDTOFactory()
    #
    #     response=interactor.wrapper(details)
    #
    #










