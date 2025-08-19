from django.contrib import admin
from ridebooking.models import User, Ride, Vehicle, UserVehicle, RidePreference, Booking, Review


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'name', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email')
    readonly_fields = ('user_id', 'created_at')
    ordering = ('-created_at',)


@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ('ride_id', 'rider_user', 'from_location', 'to_location', 'departure_datetime', 'price_per_seat', 'available_seat')
    list_filter = ('departure_datetime', 'price_per_seat', 'available_seat')
    search_fields = ('from_location', 'to_location', 'rider_user__name', 'rider_user__email')
    readonly_fields = ('ride_id',)
    ordering = ('-departure_datetime',)


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_id', 'name', 'category', 'car_type')
    list_filter = ('category', 'car_type')
    search_fields = ('name',)
    readonly_fields = ('vehicle_id',)
    ordering = ('name',)


@admin.register(UserVehicle)
class UserVehicleAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner_user', 'vehicle', 'vehicle_number')
    list_filter = ('vehicle__category', 'vehicle__car_type')
    search_fields = ('owner_user__name', 'owner_user__email', 'vehicle_number')
    ordering = ('owner_user__name',)


@admin.register(RidePreference)
class RidePreferenceAdmin(admin.ModelAdmin):
    list_display = ('id', 'ride', 'preference_type')
    list_filter = ('preference_type',)
    search_fields = ('ride__from_location', 'ride__to_location')
    ordering = ('ride__departure_datetime',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'ride', 'passenger_user', 'seats_booked', 'status', 'booked_at')
    list_filter = ('status', 'booked_at', 'seats_booked')
    search_fields = ('passenger_user__name', 'passenger_user__email', 'ride__from_location', 'ride__to_location')
    readonly_fields = ('booked_at',)
    ordering = ('-booked_at',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'ride', 'reviewer_user', 'reviewee_user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('comment', 'reviewer_user__name', 'reviewee_user__name')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
