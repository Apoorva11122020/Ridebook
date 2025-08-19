# -*- coding: utf-8 -*-
# snapshottest: v1 - https://goo.gl/zC4yUc
from __future__ import unicode_literals

from snapshottest import Snapshot


snapshots = Snapshot()

snapshots['TestCase01SearchRidesAPITestCase.test_case body'] = [
    {
        'available_seats': 3,
        'departure_datetime': '2099-12-31T10:00:00',
        'from_location': 'string',
        'price_per_seat': 350.0,
        'ride_id': 5678,
        'rider': {
            'name': 'Alice',
            'rating': 0.0
        },
        'to_location': 'string',
        'vehicle': {
            'car_type': 'sedan',
            'category': 'car',
            'vehicle_number': 'KA01AB1234'
        }
    }
]

snapshots['TestCase01SearchRidesAPITestCase.test_case status_code'] = '200'
