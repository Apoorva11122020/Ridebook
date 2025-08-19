class InvalidVehicleDataException(Exception):
    pass
class InvalidUserVehicleQuery(Exception):
    pass
class InvalidUserVehicleDataException(Exception):
    pass

class InvalidVehicleIdException(Exception):
    pass

class DuplicateVehicleNumberException(Exception):
    pass
class InvalidRideDataException(Exception):
    pass

class UserDoesNotOwnVehicleException(Exception):
    pass

class InvalidVehicleNumberException(Exception):
    pass

class InvalidRideSearchException(Exception):
    pass

class DuplicateBookingError(Exception):
    pass

class RideNotFoundError(Exception):
    pass
class SeatsUnavailableError(Exception):
    pass

class BookingNotFoundException(Exception):
    pass

class InvalidStatusTransitionException(Exception):
    pass

class UserDoesNotExist(Exception):
    pass

class InvalidUserDataException(Exception):
    pass