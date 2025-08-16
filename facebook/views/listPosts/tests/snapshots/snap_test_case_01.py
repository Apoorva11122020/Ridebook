# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01ListPostsAPITestCase::test_case body'] = [
    {
        'content': 'string',
        'id': 1,
        'posted_at': '2099-12-31 00:00:00',
        'posted_by': {
            'id': 1,
            'name': 'string',
            'profile_pic': 'string'
        }
    }
]

snapshots['TestCase01ListPostsAPITestCase::test_case header_params'] = {
    'Allow': 'GET, OPTIONS',
    'Content-Language': 'en',
    'Content-Length': '123',
    'Content-Type': 'application/json',
    'Vary': 'Accept-Language, origin',
    'X-Frame-Options': 'DENY'
}

snapshots['TestCase01ListPostsAPITestCase::test_case status'] = 200
