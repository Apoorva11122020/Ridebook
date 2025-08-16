# facebook/tests/storage/test_reaction_storage.py

import pytest
from facebook.tests.factories.models import PostFactory
from facebook.tests.factories.models import CommentFactory
from facebook.tests.factories.models import ReactionFactory
from facebook.tests.factories.storage_dtos import ReactionDTOFactory, PostDetailsDTOFactory
from facebook.storages.reaction_storage_implementation import ReactionStorageImplementation
from facebook.exceptions.custom_exceptions import InvalidPostDataException

@pytest.mark.django_db
class TestReactionStorageImplementation:
    @pytest.fixture
    def reaction_storage(self):
        return ReactionStorageImplementation()

    def test_fetch_post_reactions_empty(self,reaction_storage):
        #Arrange
        post = PostFactory()
        expected = ReactionDTOFactory(count=0, types=[])

        # Act
        actual = reaction_storage.fetch_post_reactions(post.id)

        # Assert
        assert actual.count == expected.count
        assert actual.types == expected.types


    def test_fetch_post_reactions_returns_correct_count_and_types(self,reaction_storage):
        # Arrange
        post = PostFactory()
        # ReactionFactory.create_batch(10)
        for _ in range(5):
            ReactionFactory(post=post, reaction="Like", comment=None)
            ReactionFactory(post=post, reaction="Love", comment=None)

        expected_response = ReactionDTOFactory(count=10, types=["Like", "Love"])

        #act
        response = reaction_storage.fetch_post_reactions(post.id)

        assert response.count == expected_response.count
        assert set(response.types) == set(expected_response.types)


    def test_fetch_comment_reactions_empty(self,reaction_storage):
        # Arrange
        comment = CommentFactory()


        expected_response = ReactionDTOFactory.build(count=0, types=[])

        # Act
        actual = reaction_storage.fetch_comment_reactions(comment.id)

        # Assert
        assert type(actual) is type(expected_response)
        assert actual.count == 0
        assert actual.types == []


