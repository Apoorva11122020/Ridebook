from django.db import models
from ridebooking.models.user import User
from ridebooking.models.vehicle import Vehicle

class UserVehicle(models.Model):
    owner_user = models.ForeignKey(User, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    vehicle_number = models.CharField(max_length=50, unique=True)