from django.db import models
from ridebooking.models.user import User
from ridebooking.models.userVehicle import UserVehicle

class Ride(models.Model):
    ride_id = models.IntegerField(primary_key=True)
    rider_user = models.ForeignKey(User, on_delete=models.CASCADE)
    from_location = models.CharField(max_length=255)
    to_location = models.CharField(max_length=255)
    departure_datetime = models.DateTimeField()
    expected_arrival_time = models.DateTimeField()
    price_per_seat = models.DecimalField(max_digits=8, decimal_places=2)
    available_seat = models.PositiveIntegerField()
    special_instructions = models.TextField(blank=True, null=True)
    user_vehicle = models.ForeignKey(UserVehicle, on_delete=models.PROTECT)
