"""
# TODO: Update test case description
"""
from datetime import datetime
from django.utils import timezone
import pytest
import json
from dsu.test_cases.utils.test_utils import TestUtils
from . import APP_NAME, OPERATION_NAME, REQUEST_METHOD, URL_SUFFIX, URL_BASE_PATH

from facebook.tests.factories.models import (
    UserFactory,
    PostFactory, CommentFactory, ReactionFactory,
)
class TestCase01GetPostByIdAPITestCase(TestUtils):
    APP_NAME = APP_NAME
    URL_BASE_PATH = URL_BASE_PATH
    OPERATION_NAME = OPERATION_NAME
    REQUEST_METHOD = REQUEST_METHOD
    URL_SUFFIX = URL_SUFFIX
    SECURITY = {}

    @pytest.mark.django_db

    def test_case(self, snapshot):

        fixed_dt = datetime(2025, 8, 4, 9, 31, 34, 248471)


        user = UserFactory(id=36, name="Alice", profile_pic="alice.png")


        post = PostFactory(
            id=1234,
            content="Hello 1234",
            posted_by=user,
            posted_at=fixed_dt,
        )



        body         = {}
        path_params  = {"post_id": str(post.id)}
        query_params = {}
        headers      = {}
        response = self.make_api_call(
            body=body,
            path_params=path_params,
            query_params=query_params,
            headers=headers,
            snapshot=snapshot
        )

        assert response.status_code == 200
        data = response.json()

        snapshot.assert_match(data)
