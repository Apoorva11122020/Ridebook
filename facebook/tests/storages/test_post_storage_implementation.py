import pytest
from datetime import datetime

import django
from django.utils import timezone
from facebook.tests.factories.models import UserFactory,PostFactory
from facebook.tests.factories.storage_dtos import PostDTOFactory,PostDetailsDTOFactory
from facebook.storages.post_storage_implementation import PostStorageImplementation
from facebook.exceptions.custom_exceptions import InvalidPostDataException, InvalidPostId


@pytest.mark.django_db
class TestPostStorageImplementation:
    @pytest.fixture
    def post_storage(self):
        return  PostStorageImplementation()



    def test_get_post_details(self,post_storage):

        post_details=PostFactory()
        post_id=post_details.id

        expected_response=PostDTOFactory(
            posted_at=post_details.posted_at,
            content=post_details.content,
            id=post_details.id,
            posted_by=post_details.posted_by,
        )

        response=post_storage.fetch_post(post_id)

        assert response.id == expected_response.id

    def test_get_post_details_invalid_post_id(self,post_storage):
        post_details = PostFactory()
        post_id = post_details.id


        with pytest.raises(InvalidPostId):
            response = post_storage.fetch_post(1234)












    # def test_fetch_post_success(self):
    #     # Arrange
    #     user = UserFactory.create(name="Alice", profile_pic="alice.png")
    #     fixed_dt = datetime(2025, 8, 1, 10, 0)  # no tzinfo
    #     post = PostFactory.create(
    #         id=10,
    #         content="Hello World",
    #         posted_at=fixed_dt,
    #         posted_by=user,
    #     )
    #      # 2) Build the expected DTO (also with a naive datetime)
    #     expected = PostDTOFactory.build(
    #         id=post.id,
    #         content = "Hello World",
    #         posted_at = fixed_dt,
    #         posted_by = user.id,
    #     )
    #
    #     # Act
    #     actual = self.storage.fetch_post(post.id)
    #
    #     # Assert
    #     assert type(actual) is type(expected)
    #     assert actual.id         == expected.id
    #     assert actual.content    == expected.content
    #     assert actual.posted_at  == expected.posted_at
    #     assert actual.posted_by  == expected.posted_by
    #
    # def test_fetch_post_not_found_raises(self):
    #     # Arrange
    #     missing_id = 9999
    #
    #     # Act & Assert
    #     with pytest.raises(InvalidPostDataException) as excinfo:
    #         self.storage.fetch_post(missing_id)
    #
    #     assert str(excinfo.value) == f"Post {missing_id} not found"