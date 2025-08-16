

REQUEST_BODY_JSON = """
{
    "from_location": "string",
    "to_location": "string",
    "date": "2099-12-31",
    "vehicle_category": "car",
    "preferences": [
        "string"
    ]
}
"""


RESPONSE_200_JSON = """
[
    {
        "ride_id": 1,
        "from_location": "string",
        "to_location": "string",
        "departure_datetime": "2099-12-31 00:00:00",
        "price_per_seat": 1.1,
        "available_seats": 1,
        "rider": {
            "name": "string",
            "rating": 1.1
        },
        "vehicle": {
            "category": "car",
            "car_type": "sedan",
            "vehicle_number": "string"
        }
    }
]
"""

