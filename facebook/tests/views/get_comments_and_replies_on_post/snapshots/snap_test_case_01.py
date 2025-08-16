# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01GetCommentsAndRepliesOnPostAPITestCase.test_case 1'] = [
    {
        'comment_content': 'Hello 1234',
        'commented_at': '2025-08-04T09:31:34.248471',
        'commenter': {
            'name': 'Alice',
            'profile_pic': 'alice.png',
            'user_id': 36
        },
        'post_id': 1234,
        'replies': [
        ],
        'replies_count': 0
    }
]

snapshots['TestCase01GetCommentsAndRepliesOnPostAPITestCase.test_case body'] = [
    {
        'comment_content': 'Hello 1234',
        'commented_at': '2025-08-04T09:31:34.248471',
        'commenter': {
            'name': 'Alice',
            'profile_pic': 'alice.png',
            'user_id': 36
        },
        'post_id': 1234,
        'replies': [
        ],
        'replies_count': 0
    }
]

snapshots['TestCase01GetCommentsAndRepliesOnPostAPITestCase.test_case status_code'] = '200'
