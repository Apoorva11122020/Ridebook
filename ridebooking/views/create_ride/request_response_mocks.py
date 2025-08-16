

REQUEST_BODY_JSON = """
{
    "from_location": "string",
    "to_location": "string",
    "departure_datetime": "2099-12-31 00:00:00",
    "expected_arrival_time": "2099-12-31 00:00:00",
    "price_per_seat": 1.1,
    "available_seats": 1,
    "preferences": [
        "string"
    ],
    "vehicle_details": {
        "name": "string",
        "category": "string",
        "car_type": "string",
        "vehicle_number": "string"
    }
}
"""


RESPONSE_201_JSON = """
{
    "ride_id": 1,
    "rider": {
        "user_id": 1,
        "name": "string",
        "email": "string",
        "created_at": "2099-12-31 00:00:00"
    },
    "from_location": "string",
    "to_location": "string",
    "departure_datetime": "2099-12-31 00:00:00",
    "expected_arrival_time": "2099-12-31 00:00:00",
    "price_per_seat": 1.1,
    "available_seats": 1,
    "special_instructions": "string",
    "vehicle": {
        "id": 1,
        "vehicle_number": "string",
        "vehicle_details": {
            "id": 1,
            "name": "string",
            "category": "car",
            "car_type": "sedan"
        }
    },
    "preferences": {
        "smoking": true,
        "music": true,
        "pets": true,
        "ac": true
    }
}
"""

