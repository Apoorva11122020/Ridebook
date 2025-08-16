from django.db import models

class Vehicle(models.Model):
    CATEGORY_CHOICES = [
        ('car', 'Car'),
        ('auto', 'Auto'),
    ]
    CAR_TYPE_CHOICES = [
        ('sedan', 'Sedan'),
        ('suv', 'SUV'),
    ]

    vehicle_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    car_type = models.CharField(max_length=10, choices=CAR_TYPE_CHOICES, null=True, blank=True)