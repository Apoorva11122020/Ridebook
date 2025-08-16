# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01ListUsersAPITestCase::test_case body'] = [
    {
        'id': 1,
        'name': 'string',
        'profile_pic': 'string'
    }
]

snapshots['TestCase01ListUsersAPITestCase::test_case header_params'] = {
    'Allow': 'GET, OPTIONS',
    'Content-Language': 'en',
    'Content-Length': '49',
    'Content-Type': 'application/json',
    'Vary': 'Accept-Language, origin',
    'X-Frame-Options': 'DENY'
}

snapshots['TestCase01ListUsersAPITestCase::test_case status'] = 200
