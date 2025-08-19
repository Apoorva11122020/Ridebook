

REQUEST_BODY_JSON = """
{
    "ride_id": 1,
    "seats_booked": 1
}
"""


RESPONSE_201_JSON = """
{
    "id": 1,
    "ride_id": 1,
    "passenger": {
        "user_id": "string",
        "name": "string",
        "email": "string",
        "created_at": "2099-12-31 00:00:00"
    },
    "seats_booked": 1,
    "status": "pending",
    "booked_at": "2099-12-31 00:00:00",
    "cancelled_at": "2099-12-31 00:00:00",
    "cancellation_reason": "string"
}
"""

