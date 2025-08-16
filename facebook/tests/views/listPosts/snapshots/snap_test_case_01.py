# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01ListPostsAPITestCase.test_case body'] = [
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

snapshots['TestCase01ListPostsAPITestCase.test_case status_code'] = '200'
