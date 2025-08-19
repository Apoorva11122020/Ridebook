# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01RegisterUserAPITestCase.test_case body'] = {
    'password': [
        'Ensure this field has at least 8 characters.'
    ]
}

snapshots['TestCase01RegisterUserAPITestCase.test_case status_code'] = '400'
