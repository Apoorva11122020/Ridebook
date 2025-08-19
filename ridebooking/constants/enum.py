from enum import Enum


class VehicleCategory(Enum):
    CAR = "car"
    AUTO = "auto"


class CarType(Enum):
    SEDAN = "sedan"
    SUV = "suv"


class RidePreference(Enum):
    SMOKING = "smoking"
    MUSIC = "music"
    PETS = "pets"
    AC = "ac"


class SearchVehicleCategory(Enum):
    ALL = "all"
    CAR = "car"
    AUTO = "auto"


class BookingStatus(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    DECLINED = "declined"


class BookingStatusTransition(Enum):
    PENDING_TO_CONFIRMED = ("pending", "confirmed")
    PENDING_TO_DECLINED = ("pending", "declined")
    PENDING_TO_CANCELLED = ("pending", "cancelled")
    CONFIRMED_TO_CANCELLED = ("confirmed", "cancelled")
