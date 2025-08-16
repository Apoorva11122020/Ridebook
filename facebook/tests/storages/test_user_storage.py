import pytest
from django.core.exceptions import ObjectDoesNotExist

from facebook.exceptions.custom_exceptions import InvalidUserId
from facebook.tests.factories.models import UserFactory
from facebook.tests.factories.storage_dtos import UserDTOFactory
from facebook.storages.user_storage import UserStorageImplementation

@pytest.mark.django_db
class TestUserStorageImplementation:
    @pytest.fixture
    def user_storage(self):
        return UserStorageImplementation()

    def test_get_all_user_empty(self,user_storage):
        response = user_storage.get_all_user()

        # Assert
        assert response == []

    def test_get_all_user_with_users(self, user_storage):
        # Arrange
        user_details = UserFactory()
        user_id = user_details.id

        expected_response=[
            UserDTOFactory(
            name=user_details.name,
            profile_pic=user_details.profile_pic,
        )
            ]

        response=user_storage.get_all_user()
        assert len(response) == 1
        assert response[0].name == user_details.name
        assert response[0].profile_pic == user_details.profile_pic




    def test_fetch_user_details_success(self,user_storage):
        # Arrange
        user_details = UserFactory()
        expected_response = (

                UserDTOFactory(
            name=user_details.name,
            profile_pic=user_details.profile_pic,
        )
        )
        response = user_storage.fetch_user_details(user_details.id)

        assert response.name == expected_response.name
        assert response.profile_pic == expected_response.profile_pic

    def test_fetch_user_details_not_found_raises(self,user_storage):
        # Arrange
        user_details = UserFactory()
        user_id=user_details.id

        # Act & Assert
        with pytest.raises(InvalidUserId):
            response = user_storage.fetch_user_details(1234)
