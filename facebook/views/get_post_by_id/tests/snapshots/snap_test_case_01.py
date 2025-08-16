# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01GetPostByIdAPITestCase::test_case body'] = b'<!doctype html>\n<html lang="en">\n<head>\n  <title>Not Found</title>\n</head>\n<body>\n  <h1>Not Found</h1><p>The requested resource was not found on this server.</p>\n</body>\n</html>'

snapshots['TestCase01GetPostByIdAPITestCase::test_case header_params'] = {
    'Content-Language': 'en',
    'Content-Length': '179',
    'Content-Type': 'text/html; charset=utf-8',
    'Vary': 'Accept-Language, origin',
    'X-Frame-Options': 'DENY'
}

snapshots['TestCase01GetPostByIdAPITestCase::test_case status'] = 404
