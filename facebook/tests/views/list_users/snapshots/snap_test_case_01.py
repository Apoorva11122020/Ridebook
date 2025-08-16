# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01ListUsersAPITestCase.test_case body'] = [
    {
        'id': 1,
        'name': 'string',
        'profile_pic': 'string'
    }
]

snapshots['TestCase01ListUsersAPITestCase.test_case status_code'] = '200'
