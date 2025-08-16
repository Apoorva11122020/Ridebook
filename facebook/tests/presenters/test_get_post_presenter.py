

import pytest
import json
from datetime import datetime
from django.utils import timezone
from django.http import JsonResponse

from facebook.interactors.dtos.post_details_dto import CommentReplyDTO
from facebook.tests.factories.storage_dtos import ReactionDTOFactory, CommentDTOFactory, PostDetailsDTOFactory, \
    PostDetailsCommentDTOFactory
from facebook.presenters.get_post_presenter import GetPostPresenterImplementation

@pytest.fixture
def presenter():
    return GetPostPresenterImplementation()

@pytest.fixture
def fixed_dt():
    return datetime(2025, 8, 1, 12, 0, tzinfo=timezone.get_default_timezone())

class TestGetPostPresenter:

    def test_get_post_details_response_empty_comments(self, presenter, fixed_dt):
        # Arrange
        post_dto = PostDetailsDTOFactory(
            posted_at=fixed_dt,
            comments=[],
            comment_count=0,
            reactions=ReactionDTOFactory(count=0, types=[]),
        )


        # Act
        response = presenter.get_post_details_response(post_dto)

        # Assert
        assert isinstance(response, JsonResponse)
        assert response.status_code == 200

        data = json.loads(response.content)
        assert data["post_id"] == post_dto.post_id
        assert data["posted_by"]["user_id"] == post_dto.posted_by_user_id
        assert data["posted_by"]["name"] == post_dto.posted_by_name
        assert data["posted_by"]["profile_pic"] == post_dto.posted_by_profile_pic
        assert data["posted_at"] == fixed_dt.isoformat()
        assert data["post_content"] == post_dto.post_content
        assert data["reactions"]["count"] == 0
        assert data["reactions"]["type"] == []
        assert data["comments"] == []
        assert data["comment_count"] == 0

    def test_get_post_details_response_with_comments_and_replies(self, presenter, fixed_dt):
        # Arrange
        reaction = ReactionDTOFactory.build(count=2, types=["Love", "Wow"])

        reply = CommentDTOFactory(
            comment_id=2,
            commenter_user_id=3,
            commenter_name="ReplyUser",
            commenter_profile_pic="reply.png",
            commented_at=fixed_dt,
            comment_content="This is a reply",
            reactions=reaction,
            replies_count=0,
            replies=[],
        )

        comment = CommentDTOFactory(
            comment_id=1,
            commenter_user_id=2,
            commenter_name="CommentUser",
            commenter_profile_pic="comment.png",
            commented_at=fixed_dt,
            comment_content="This is a comment",
            reactions=reaction,
            replies_count=1,
            replies=[reply],
        )

        post_dto = PostDetailsDTOFactory(
            post_id=5,
            posted_by_user_id=1,
            posted_by_name="Poster",
            posted_by_profile_pic="poster.png",
            posted_at=fixed_dt,
            post_content="Hello world!",
            reactions=reaction,
            comments=[comment],
            comment_count=1,
        )

        # Act
        response = presenter.get_post_details_response(post_dto)

        # Assert
        assert isinstance(response, JsonResponse)
        assert response.status_code == 200

        data = json.loads(response.content)
        assert data["post_id"] == 5
        assert data["posted_by"]["user_id"] == 1
        assert data["posted_by"]["name"] == "Poster"
        assert data["posted_by"]["profile_pic"] == "poster.png"
        assert data["posted_at"] == fixed_dt.isoformat()
        assert data["post_content"] == "Hello world!"
        assert set(data["reactions"]["type"]) == {"Love", "Wow"}
        assert data["reactions"]["count"] == 2
        assert data["comment_count"] == 1

        c = data["comments"][0]

        assert c["comment_id"] == 1
        assert c["commenter"]["user_id"] == 2
        assert c["commenter"]["name"] == "CommentUser"
        assert c["commenter"]["profile_pic"] == "comment.png"
        assert c["commented_at"] == fixed_dt.isoformat()
        assert c["comment_content"] == "This is a comment"
        assert set(c["reactions"]["type"]) == {"Love", "Wow"}
        assert c["reactions"]["count"] == 2
        assert c["replies_count"] == 1

        r = c["replies"][0]
        assert r["comment_id"] == 2
        assert r["commenter"]["user_id"] == 3
        assert r["commenter"]["name"] == "ReplyUser"
        assert r["commenter"]["profile_pic"] == "reply.png"
        assert r["commented_at"] == fixed_dt.isoformat()
        assert r["comment_content"] == "This is a reply"
        assert set(r["reactions"]["type"]) == {"Love", "Wow"}
        assert r["reactions"]["count"] == 2
        assert r["replies_count"] == 0
        assert r["replies"] == []

    def test_get_invalid_post_id_response(self, presenter):
        # Act
        response = presenter.get_invalid_post_id_response()

        # Assert
        assert response.status_code == 404
        data = json.loads(response.content)
        assert data["message"] == "Invalid post ID"

#new
    def test_get_post_comments_replies_response_returns_valid_json(self):
        # Arrange
        presenter = GetPostPresenterImplementation()
        reply_dto = CommentReplyDTO(
            comment_id=2,
            commenter_user_id=20,
            commenter_name="Reply User",
            commenter_profile_pic="reply_pic.jpg",
            commented_at=datetime(2024, 8, 1, 15, 30),
            comment_content="Reply content",
            replies_count=0,
            replies=[]
        )

        comment_dto = CommentReplyDTO(
            comment_id=1,
            commenter_user_id=10,
            commenter_name="Comment User",
            commenter_profile_pic="comment_pic.jpg",
            commented_at=datetime(2024, 8, 1, 14, 0),
            comment_content="Comment content",
            replies_count=1,
            replies=[reply_dto]
        )

        post_dto = PostDetailsCommentDTOFactory(
            post_id=100,
            posted_by_user_id=1,
            posted_by_name="Post Author",
            posted_by_profile_pic="profile.jpg",
            posted_at=datetime(2024, 8, 1, 13, 0),
            comment_content="Post content",
            comments=[comment_dto],
            comment_count=1
        )

        # Act
        response: JsonResponse = presenter.get_post_comments_replies_response(post_dto)
        response_content = json.loads(response.content)

        # Assert
        assert response.status_code == 200
        assert isinstance(response, JsonResponse)
        assert isinstance(response_content, list)
        assert response_content[0]["post_id"] == 100
        assert response_content[0]["commenter"]["user_id"] == 1
        assert response_content[0]["comment_content"] == "Post content"
        assert response_content[0]["replies_count"] == 1
        assert response_content[0]["replies"][0]["comment_id"] == 1
        assert response_content[0]["replies"][0]["replies"][0]["comment_content"] == "Reply content"



