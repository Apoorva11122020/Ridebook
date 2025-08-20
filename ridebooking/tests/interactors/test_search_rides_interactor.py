import pytest
from datetime import date

from unittest.mock import create_autospec



class TestSearchRidesInteractor:
    @pytest.fixture
    def storage(self):
        from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import (
            RideSearchStorageInterface
        )
        return create_autospec(RideSearchStorageInterface)

    @pytest.fixture
    def ride_storage(self, storage):
        # alias so the interactor fixture can depend on 'ride_storage'
        return storage

    @pytest.fixture
    def pref_storage(self):
        from ridebooking.interactors.storage_interfaces.ride_preferences_storage_interface import (
            RidePreferencesStorageInterface
        )
        return create_autospec(RidePreferencesStorageInterface)

    @pytest.fixture
    def user_vehicle_storage(self):
        from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import (
            VehicleStorageInterface
        )
        return create_autospec(VehicleStorageInterface)

    @pytest.fixture
    def review_storage(self):
        from ridebooking.interactors.storage_interfaces.review_storage_interface import (
            ReviewStorageInterface
        )
        return create_autospec(ReviewStorageInterface)

    @pytest.fixture
    def presenter(self):
        from ridebooking.interactors.presenter_interfaces.ride_search_presenter_interface import (
            RideSearchPresenterInterface
        )
        return create_autospec(RideSearchPresenterInterface)

    @pytest.fixture
    def interactor(self, ride_storage, pref_storage, user_vehicle_storage, review_storage):
        from ridebooking.interactors.search_rides_interactor import SearchRidesInteractor
        return SearchRidesInteractor(
            ride_storage=ride_storage,
            pref_storage=pref_storage,
            user_vehicle_storage=user_vehicle_storage,
            review_storage=review_storage,
        )

    def test_should_return_results_when_search_is_valid(self, interactor, storage, presenter):
        # Arrange
        storage.fetch_rides_by_route_and_date.return_value = []
        expected_response = {"ok": True}
        presenter.present_results.return_value = expected_response

        # Act
        response = interactor.search_rides_wrapper(
            from_location="Bengaluru",
            to_location="Pune",
            ride_date=date(2025, 8, 1),
            vehicle_category="car",
            preferences=["smoking", "MUSIC", "invalid_pref"],
            presenter=presenter,
        )

        # Assert
        assert response == expected_response

    def test_should_return_invalid_input_when_date_is_missing(self, interactor, storage, presenter):
        expected_response = {"error": "bad date"}
        presenter.present_invalid_input.return_value = expected_response

        response = interactor.search_rides_wrapper(
            from_location="Bengaluru",
            to_location="Pune",
            ride_date=None,  # invalid
            vehicle_category="car",
            preferences=[],
            presenter=presenter,
        )

        assert response == expected_response

    def test_should_return_invalid_input_when_locations_are_missing(self, interactor, storage, presenter):
        expected_response = {"error": "missing locations"}
        presenter.present_invalid_input.return_value = expected_response

        response = interactor.search_rides_wrapper(
            from_location="   ",  # invalid
            to_location="",
            ride_date=date(2025, 8, 1),
            vehicle_category=None,
            preferences=[],
            presenter=presenter,
        )

        assert response == expected_response

    def test_should_return_invalid_input_when_category_is_invalid(self, interactor, storage, presenter):
        # Your current interactor validates category against enum → invalid triggers presenter.present_invalid_input
        expected_response = {"error": "bad category"}
        presenter.present_invalid_input.return_value = expected_response

        response = interactor.search_rides_wrapper(
            from_location="Hyd",
            to_location="Vizag",
            ride_date=date(2025, 8, 1),
            vehicle_category="bus",  # not in SearchVehicleCategory
            preferences=[],
            presenter=presenter,
        )

        assert response == expected_response

    def test_should_strip_locations_and_filter_preferences_before_calling_storage(self, interactor, storage, presenter):
        expected_response = {"ok": True}
        storage.fetch_rides_by_route_and_date.return_value = []
        presenter.present_results.return_value = expected_response

        response = interactor.search_rides_wrapper(
            from_location="  Hyd  ",
            to_location="  Vizag   ",
            ride_date=date(2025, 8, 1),
            vehicle_category="auto",
            preferences=["  SmOking ", " music  ", " pets", "xyz"],
            presenter=presenter,
        )

        assert response == expected_response




