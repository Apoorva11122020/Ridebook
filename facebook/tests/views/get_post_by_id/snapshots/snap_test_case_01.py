# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01GetPostByIdAPITestCase.test_case 1'] = {
    'comment_count': 0,
    'comments': [
    ],
    'post_content': 'Hello 1234',
    'post_id': 1234,
    'posted_at': '2025-08-04T09:31:34.248471',
    'posted_by': {
        'name': 'Alice',
        'profile_pic': 'alice.png',
        'user_id': 36
    },
    'reactions': {
        'count': 0,
        'type': [
        ]
    }
}

snapshots['TestCase01GetPostByIdAPITestCase.test_case body'] = {
    'comment_count': 0,
    'comments': [
    ],
    'post_content': 'Hello 1234',
    'post_id': 1234,
    'posted_at': '2025-08-04T09:31:34.248471',
    'posted_by': {
        'name': 'Alice',
        'profile_pic': 'alice.png',
        'user_id': 36
    },
    'reactions': {
        'count': 0,
        'type': [
        ]
    }
}

snapshots['TestCase01GetPostByIdAPITestCase.test_case status_code'] = '200'
