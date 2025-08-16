# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01UpdateUsersAPITestCase::test_case body'] = b''

snapshots['TestCase01UpdateUsersAPITestCase::test_case header_params'] = {
    'Allow': 'OPTIONS, PUT',
    'Content-Language': 'en',
    'Content-Length': '0',
    'Content-Type': 'text/html; charset=utf-8',
    'Vary': 'Accept-Language, origin',
    'X-Frame-Options': 'DENY'
}

snapshots['TestCase01UpdateUsersAPITestCase::test_case status'] = 200
