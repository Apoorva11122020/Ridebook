# ruff: noqa: F901, RSE102
# pylint: disable=E1102, E0711, W0246

import logging

from rest_framework.authentication import (BaseAuthentication)

logger = logging.getLogger(__name__)


class APIKeyAuthentication(BaseAuthentication):
    """Token based authentication using the JSON Web Token standard."""

    def __init__(self):
        super().__init__()

    def authenticate(self, request):
        raise NotImplemented()
