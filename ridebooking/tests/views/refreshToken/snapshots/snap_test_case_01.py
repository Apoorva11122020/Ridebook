# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01RefreshTokenAPITestCase.test_case body'] = {
    'error': {
        'code': 401,
        'details': None,
        'message': 'Invalid or expired refresh token'
    },
    'success': False
}

snapshots['TestCase01RefreshTokenAPITestCase.test_case status_code'] = '401'
