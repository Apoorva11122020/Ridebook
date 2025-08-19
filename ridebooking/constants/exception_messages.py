# User Registration Validation Messages
NAME_REQUIRED_MESSAGE = "Field 'name' is required and must be non-empty."
NAME_LENGTH_MESSAGE = "Field 'name' must be between 2 and 100 characters."
EMAIL_REQUIRED_MESSAGE = "Field 'email' is required and must be non-empty."
EMAIL_LENGTH_MESSAGE = "Field 'email' must not exceed 255 characters."
EMAIL_INVALID_MESSAGE = "Field 'email' must be a valid email address."
PASSWORD_REQUIRED_MESSAGE = "Field 'password' is required and must be non-empty."
PASSWORD_LENGTH_MESSAGE = "Field 'password' must be between 8 and 128 characters."

# User Login Validation Messages
LOGIN_EMAIL_REQUIRED_MESSAGE = "Field 'email' is required and must be non-empty."
LOGIN_EMAIL_LENGTH_MESSAGE = "Field 'email' must not exceed 255 characters."
LOGIN_EMAIL_INVALID_MESSAGE = "Field 'email' must be a valid email address."
LOGIN_PASSWORD_REQUIRED_MESSAGE = "Field 'password' is required and must be non-empty."

# Token Refresh Validation Messages
REFRESH_TOKEN_REQUIRED_MESSAGE = "Field 'refresh_token' is required and must be non-empty."

# User ID Validation Messages
USER_ID_REQUIRED_MESSAGE = "User ID is required."

# Vehicle Validation Messages
VEHICLE_NAME_REQUIRED_MESSAGE = "Field 'name' is required and must be non-empty."
VEHICLE_CATEGORY_INVALID_MESSAGE = "Field 'category' must be one of 'car', 'auto'."
VEHICLE_CAR_TYPE_INVALID_MESSAGE = "Field 'car_type' must be one of 'sedan', 'suv'."
VEHICLE_CAR_TYPE_NULL_MESSAGE = "Field 'car_type' must be null when category is 'auto'."

# User Vehicle Validation Messages
USER_VEHICLE_ID_INVALID_MESSAGE = "Field 'vehicle_id' must be a positive integer."
USER_VEHICLE_NUMBER_REQUIRED_MESSAGE = "Field 'vehicle_number' is required and must be a non-empty string."

# Ride Validation Messages
RIDE_ID_INVALID_MESSAGE = "'ride_id' must be a positive integer."
RIDE_FROM_LOCATION_REQUIRED_MESSAGE = "'from_location' and 'to_location' are required."
RIDE_DATETIME_REQUIRED_MESSAGE = "Both 'departure_datetime' and 'expected_arrival_time' must be valid date-time strings."
RIDE_ARRIVAL_AFTER_DEPARTURE_MESSAGE = "'expected_arrival_time' must be after 'departure_datetime'."
RIDE_AVAILABLE_SEATS_INVALID_MESSAGE = "'available_seats' must be >= 1."
RIDE_PRICE_PER_SEAT_INVALID_MESSAGE = "'price_per_seat' must be >= 0."
RIDE_PRICE_PER_SEAT_NUMBER_MESSAGE = "'price_per_seat' must be a number."
RIDE_USER_VEHICLE_ID_INVALID_MESSAGE = "Field 'user_vehicle_id' must be a positive integer."

# Search Ride Validation Messages
SEARCH_RIDE_DATE_REQUIRED_MESSAGE = "'date' is required."
SEARCH_RIDE_LOCATIONS_REQUIRED_MESSAGE = "'from_location' and 'to_location' are required."

# Booking Validation Messages
BOOKING_RIDE_ID_INVALID_MESSAGE = "'ride_id' must be a positive integer."
BOOKING_SEATS_BOOKED_INVALID_MESSAGE = "'seats_booked' must be >= 1."

# Review Validation Messages
REVIEW_RIDE_ID_INVALID_MESSAGE = "'ride_id' must be a positive integer."
REVIEW_RATING_INVALID_MESSAGE = "'rating' must be an integer between 1 and 5."

# Booking Status Validation Messages
BOOKING_STATUS_INVALID_MESSAGE = "Unsupported status"
BOOKING_STATUS_TRANSITION_INVALID_MESSAGE = "Cannot transition from '{current}' to '{new_status}'"
BOOKING_ID_INVALID_MESSAGE = "Invalid booking ID"
