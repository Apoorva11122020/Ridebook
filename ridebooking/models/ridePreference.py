from django.db import models
from ridebooking.models.ride import Ride


class RidePreference(models.Model):
    PREFERENCE_TYPES = [
        ('smoking', 'Smoking'),
        ('music', 'Music'),
        ('pets', 'Pets'),
        ('ac', 'AC'),
    ]

    ride = models.ForeignKey(Ride, on_delete=models.CASCADE)
    preference_type = models.CharField(max_length=20, choices=PREFERENCE_TYPES)