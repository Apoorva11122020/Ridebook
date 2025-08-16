from django.db import models
from ridebooking.models.user import User
from ridebooking.models.ride import Ride

class Review(models.Model):
    ride = models.ForeignKey(Ride, on_delete=models.CASCADE)
    reviewer_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviewer_user")
    reviewee_user = models.ForeignKey(User, on_delete=models.CASCADE,related_name="reviewee_user")
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField()