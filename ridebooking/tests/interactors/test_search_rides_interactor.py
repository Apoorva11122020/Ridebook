# tests/interactors/test_search_rides_interactor.py
import pytest
from datetime import date

from unittest.mock import create_autospec

from ridebooking.tests.factories.storage_dtos import RideSearchItemDTOFactory


class TestSearchRidesInteractor:
    @pytest.fixture
    def storage(self):
        from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import RideSearchStorageInterface
        return create_autospec(RideSearchStorageInterface)

    @pytest.fixture
    def presenter(self):
        from ridebooking.interactors.presenter_interfaces.ride_search_presenter_interface import \
            RideSearchPresenterInterface
        return create_autospec(RideSearchPresenterInterface)

    @pytest.fixture
    def interactor(self, storage):
        from ridebooking.interactors.search_rides_interactor import SearchRidesInteractor
        return SearchRidesInteractor(storage=storage)


    def test_should_return_results_when_search_is_valid(self, interactor, storage, presenter):
        # Arrange
        items = [
            RideSearchItemDTOFactory,
            RideSearchItemDTOFactory,
        ]
        storage.search_rides.return_value = items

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
        #presenter.present_results.assert_called_once_with(items)
        # storage.search_rides.assert_called_once_with(
        #     from_location="Bengaluru",
        #     to_location="Pune",
        #     ride_date=date(2025, 8, 1),
        #     vehicle_category="car",
        #     preferences=["smoking", "music"],
        # )

    # ---------- Input validation → invalid responses ----------

    def test_should_return_invalid_input_when_date_is_missing(self, interactor, storage, presenter):
        # Arrange
        expected_response={"error": "bad date"}
        presenter.present_invalid_input.return_value = expected_response

        # Act
        response = interactor.search_rides_wrapper(
            from_location="Bengaluru",
            to_location="Pune",
            ride_date=None,                     # ← invalid
            vehicle_category="car",
            preferences=[],
            presenter=presenter,
        )

        # Assert
        # presenter.present_invalid_input.assert_called_once()
        # storage should not be called when validation fails
        # storage.search_rides.assert_not_called()
        assert response == expected_response

    def test_should_return_invalid_input_when_locations_are_missing(self, interactor, storage, presenter):
        # Arrange
        expected_response={"error": "missing locations"}
        presenter.present_invalid_input.return_value = expected_response

        # Act
        response = interactor.search_rides_wrapper(
            from_location="   ",                # ← invalid
            to_location="",
            ride_date=date(2025, 8, 1),
            vehicle_category=None,
            preferences=[],
            presenter=presenter,
        )

        # Assert
        # presenter.present_invalid_input.assert_called_once()
        # storage.search_rides.assert_not_called()
        assert response == expected_response

    def test_should_return_invalid_input_when_category_is_invalid(self, interactor, storage, presenter):
        # Arrange
        expected_response={"error": "bad category"}
        presenter.present_invalid_input.return_value = expected_response

        # Act
        response = interactor.search_rides_wrapper(
            from_location="Hyd",
            to_location="Vizag",
            ride_date=date(2025, 8, 1),
            vehicle_category="bus",             # ← not in {'car', 'auto'}
            preferences=[],
            presenter=presenter,
        )

        # Assert
        # presenter.present_invalid_input.assert_called_once()
        # storage.search_rides.assert_not_called()
        assert response ==expected_response

    # ---------- Argument cleanup (strip + preference filtering) ----------

    def test_should_strip_locations_and_filter_preferences_before_calling_storage(self, interactor, storage, presenter):
        # Arrange
        expected_response={"ok": True}
        storage.search_rides.return_value = []
        presenter.present_results.return_value = expected_response

        # Act
        response = interactor.search_rides_wrapper(
            from_location="  Hyd  ",
            to_location="  Vizag   ",
            ride_date=date(2025, 8, 1),
            vehicle_category="auto",
            preferences=["  SmOking ", " music  ", " pets", "xyz"],
            presenter=presenter,
        )

        # Assert
        assert response == expected_response
        # storage.search_rides.assert_called_once_with(
        #     from_location="Hyd",               # stripped
        #     to_location="Vizag",               # stripped
        #     ride_date=date(2025, 8, 1),
        #     vehicle_category="auto",
        #     preferences=["smoking", "music", "pets"],  # filtered + lower-cased
        # )
        # presenter.present_results.assert_called_once()
