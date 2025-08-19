import random
from decimal import Decimal

import factory
from factory import Sequence, Faker, SubFactory, LazyFunction, LazyAttribute
from factory.fuzzy import FuzzyInteger
from django.utils import timezone
from ridebooking.interactors.dtos.ride_search_dtos import (
    RiderInfoDTO,
    VehicleInfoDTO,
    RideSearchItemDTO,

)
from ridebooking.interactors.dtos.review_dtos import ReviewsSummaryDTO,ReviewDTO


class RiderInfoDTOFactory(factory.Factory):
    class Meta:
        model = RiderInfoDTO

    name   = Faker("rider_name")
    rating = FuzzyInteger(1, 5)


class VehicleInfoDTOFactory(factory.Factory):
    class Meta:
        model = VehicleInfoDTO

    category = Faker("random_element", elements=["car", "auto"])

    car_type = LazyAttribute(
        lambda o: random.choice(["sedan", "suv"]) if o.category == "car" else None
    )

    vehicle_number = LazyFunction(
        lambda: f"{random.choice(['MH','KA','DL','UP'])}"
    )


class RideSearchItemDTOFactory(factory.Factory):
    class Meta:
        model = RideSearchItemDTO

    ride_id           = Sequence(lambda n: n + 1)
    from_location     = Faker("city")
    to_location       = Faker("city")

    departure_datetime = LazyFunction(timezone.now)

    price_per_seat = factory.Faker("120.50")

    available_seats = FuzzyInteger(1, 6)

    rider   = SubFactory(RiderInfoDTOFactory)
    vehicle = SubFactory(VehicleInfoDTOFactory)

class ReviewsSummaryDTOFactory(factory.Factory):
    class Meta:
        model = ReviewsSummaryDTO

    reviews = LazyFunction(lambda: [ReviewsSummaryDTO, ReviewsSummaryDTO])

    average_rating = LazyAttribute(
        lambda o: (sum(r.rating for r in o.reviews) / len(o.reviews)) if o.reviews else 0.0
    )

class ReviewDTOFactory(factory.Factory):
    class Meta:
        model = ReviewDTO

    ride_id           = Sequence(lambda n: n + 1)
    reviewer_user_id  = Faker("uuid4")   # string UUID
    reviewee_user_id  = Faker("uuid4")   # string UUID
    rating            = factory.Faker("random_int", min=1, max=5)
    comment           = Faker("sentence", nb_words=8)   # optional; see trait below
    created_at        = LazyFunction(timezone.now)


