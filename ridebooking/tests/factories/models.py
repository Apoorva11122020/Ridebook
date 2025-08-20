import uuid
import random
import factory
from factory import Sequence, Faker, LazyFunction, LazyAttribute, SubFactory
from factory.fuzzy import FuzzyInteger
from future.backports.datetime import timedelta

from ridebooking.models.userVehicle import UserVehicle
from ridebooking.models.user import User
from ridebooking.models.vehicle import Vehicle
from ridebooking.models.ride import Ride
from ridebooking.models.review import Review
from django.utils import timezone



class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    user_id = LazyFunction(uuid.uuid4)
    name = factory.Faker("name")
    email = Sequence(lambda n: f"user{n}@example.com")
    password = factory.Faker("password")


class VehicleFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Vehicle

    vehicle_id = Sequence(lambda n: n + 1)
    name = Faker("word")
    category = Faker("random_element", elements=[c[0] for c in Vehicle.CATEGORY_CHOICES])
    car_type = LazyAttribute(
        lambda o: random.choice([c[0] for c in Vehicle.CAR_TYPE_CHOICES]) if o.category == "car" else None
    )







class UserVehicleFactory(factory.django.DjangoModelFactory):
    class Meta:
        model=UserVehicle

    owner_user=SubFactory(UserFactory)
    vehicle=SubFactory(VehicleFactory)
    vehicle_number=factory.Faker("KA01AB1234")



class RideFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Ride

    ride_id = Sequence(lambda n: n + 1)
    rider_user = SubFactory(UserFactory)
    user_vehicle = SubFactory(UserVehicleFactory)

    from_location = factory.Faker("city")
    to_location   = factory.Faker("city")

    departure_datetime      = LazyFunction(timezone.now)
    expected_arrival_time   = LazyFunction(lambda: timezone.now() + timedelta(hours=2))
    price_per_seat          = factory.Faker("pydecimal", left_digits=3, right_digits=2, positive=True)
    available_seat          = FuzzyInteger(1, 6)
    special_instructions    = LazyFunction(lambda: random.choice([None, "No smoking", "No music", "AC preferred"]))

class ReviewFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Review

    ride = SubFactory(RideFactory)
    reviewer_user = SubFactory(UserFactory)
    reviewee_user = SubFactory(UserFactory)

    rating = FuzzyInteger(1, 5)
    comment = LazyFunction(
        lambda: random.choice([
            None,
            "Smooth trip, on time.",
            "Driver was courteous.",
            "Clean vehicle, comfortable ride.",
            "Could improve punctuality."
        ])
    )
    created_at = LazyFunction(timezone.now)