# tests/presenters/test_ride_search_presenter.py
import json
from datetime import datetime

import pytest
from django.utils import timezone


from ridebooking.presenters.ride_search_presenter import RideSearchPresenter
from ridebooking.tests.factories.storage_dtos import (
    RiderInfoDTOFactory,
    VehicleInfoDTOFactory,
    RideSearchItemDTOFactory, ReviewsSummaryDTOFactory, ReviewDTOFactory
)


@pytest.fixture
def presenter():
    return RideSearchPresenter()


@pytest.fixture
def fixed_dt():
    return datetime(2025, 8, 1, 12, 0)


class TestRideSearchPresenter:

    def test_present_results_empty(self, presenter):
        # Arrange
        items = []

        # Act
        response = presenter.present_results(items)
        data = json.loads(response.content)

        # Assert
        assert response.status_code == 200
        assert isinstance(data, list)
        assert data == []

    def test_present_results_with_items_and_rating_default(self, presenter, fixed_dt):
        # Arrange
        # item1: rating present
        item1 = RideSearchItemDTOFactory(
            ride_id=101,
            from_location="Bengaluru",
            to_location="Pune",
            departure_datetime=fixed_dt,
            price_per_seat="123.45",  # presenter should cast to float
            available_seats=3,
            rider=RiderInfoDTOFactory(name="Alice", rating=4.6),
            vehicle=VehicleInfoDTOFactory(
                category="car", car_type="sedan", vehicle_number="KA01AB1234"
            ),
        )
        # item2: rating is None → presenter must output 0.0
        item2 = RideSearchItemDTOFactory(
            ride_id=102,
            from_location="Hyd",
            to_location="Vizag",
            departure_datetime=fixed_dt,
            price_per_seat="200.00",
            available_seats=2,
            rider=RiderInfoDTOFactory(name="Bob", rating=None),
            vehicle=VehicleInfoDTOFactory(
                category="auto", car_type=None, vehicle_number="TS09BB2222"
            ),
        )
        items = [item1, item2]

        # Act
        response= presenter.present_results(items)
        data = json.loads(response.content)

        # Assert
        assert response.status_code == 200
        assert isinstance(data, list)
        assert len(data) == 2

        d1 = data[0]
        assert d1["ride_id"] == 101
        assert d1["from_location"] == "Bengaluru"
        assert d1["to_location"] == "Pune"
        assert d1["departure_datetime"] == fixed_dt.isoformat()
        assert d1["price_per_seat"] == 123.45  # float cast
        assert d1["available_seats"] == 3
        assert d1["rider"]["name"] == "Alice"
        assert d1["rider"]["rating"] == 4.6
        assert d1["vehicle"]["category"] == "car"
        assert d1["vehicle"]["car_type"] == "sedan"
        assert d1["vehicle"]["vehicle_number"] == "KA01AB1234"

        d2 = data[1]
        assert d2["ride_id"] == 102
        assert d2["from_location"] == "Hyd"
        assert d2["to_location"] == "Vizag"
        assert d2["departure_datetime"] == fixed_dt.isoformat()
        assert d2["price_per_seat"] == 200.00
        assert d2["available_seats"] == 2
        assert d2["rider"]["name"] == "Bob"
        assert d2["rider"]["rating"] == 0.0  # default when None
        assert d2["vehicle"]["category"] == "auto"
        assert d2["vehicle"]["car_type"] is None
        assert d2["vehicle"]["vehicle_number"] == "TS09BB2222"

    # ---------- errors: invalid/unauthorized ----------

    def test_present_invalid_input(self, presenter):
        # Arrange
        msg = "from_location is required"

        # Act
        response = presenter.present_invalid_input(msg)
        data = json.loads(response.content)

        # Assert
        assert response.status_code == 400
        assert data["success"] is False
        assert data["error"]["code"] == 400
        assert data["error"]["message"] == msg
        assert data["error"]["details"] is None

    def test_present_unauthorized(self, presenter):
        # Arrange
        msg = "Invalid API key"

        # Act
        response = presenter.present_unauthorized(msg)
        data = json.loads(response.content)

        # Assert
        assert response.status_code == 401
        assert data["success"] is False
        assert data["error"]["code"] == 401
        assert data["error"]["message"] == msg
        assert data["error"]["details"] is None

    # ---------- reviews summary ----------

    def test_get_reviews_summary_response(self, presenter, fixed_dt):
        # Arrange
        review1 = ReviewDTOFactory(
            ride_id=1,
            reviewer_user_id=11,
            reviewee_user_id=21,
            rating=4,
            comment="Nice ride",
            created_at=fixed_dt,
        )
        review2 = ReviewDTOFactory(
            ride_id=2,
            reviewer_user_id=12,
            reviewee_user_id=22,
            rating=5,
            comment="Excellent",
            created_at=fixed_dt,
        )

        summary = ReviewsSummaryDTOFactory(average_rating=4.1666667, reviews=[review1, review2])

        # Act
        response = presenter.get_reviews_summary_response(summary)
        data = json.loads(response.content)

        # Assert
        assert response.status_code == 200
        assert data["average_rating"] == 4.17  # rounded to 2 decimals

        assert isinstance(data["reviews"], list)
        assert len(data["reviews"]) == 2

        r1 = data["reviews"][0]
        assert r1["ride_id"] == 1
        assert r1["reviewer_user_id"] == 11
        assert r1["reviewee_user_id"] == 21
        assert r1["rating"] == 4
        assert r1["comment"] == "Nice ride"
        assert r1["created_at"] == fixed_dt.isoformat()

        r2 = data["reviews"][1]
        assert r2["ride_id"] == 2
        assert r2["reviewer_user_id"] == 12
        assert r2["reviewee_user_id"] == 22
        assert r2["rating"] == 5
        assert r2["comment"] == "Excellent"
        assert r2["created_at"] == fixed_dt.isoformat()

    # ---------- invalid user id envelope ----------

    def test_invalid_user_id(self, presenter):
        # Arrange
        msg = "user_id must be a valid UUID"

        # Act
        response = presenter.invalid_user_id(msg)
        data = json.loads(response.content)

        # Assert
        assert response.status_code == 400
        assert data["success"] is False
        assert data["error"]["code"] == 400
        assert data["error"]["message"] == msg
        assert data["error"]["details"] is None
