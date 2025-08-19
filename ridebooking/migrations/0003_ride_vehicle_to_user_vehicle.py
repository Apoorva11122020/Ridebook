# Generated manually to handle vehicle_id to user_vehicle_id transition

import django.db.models.deletion
from django.db import migrations, models


def migrate_vehicle_to_user_vehicle(apps, schema_editor):
    Ride = apps.get_model('ridebooking', 'Ride')
    UserVehicle = apps.get_model('ridebooking', 'UserVehicle')
    
    for ride in Ride.objects.all():
        try:
            user_vehicle = UserVehicle.objects.filter(
                vehicle_id=ride.vehicle_id,
                owner_user_id=ride.rider_user_id
            ).first()
            
            if user_vehicle:
                ride.user_vehicle_id = user_vehicle.id
                ride.save()
                print(f"Migrated Ride {ride.ride_id} to UserVehicle {user_vehicle.id}")
            else:
                print(f"Warning: No UserVehicle found for Ride {ride.ride_id} with vehicle_id={ride.vehicle_id} and rider_user_id={ride.rider_user_id}")
        except Exception as e:
            print(f"Error migrating Ride {ride.ride_id}: {e}")


def reverse_migrate_user_vehicle_to_vehicle(apps, schema_editor):
    Ride = apps.get_model('ridebooking', 'Ride')
    
    for ride in Ride.objects.all():
        if hasattr(ride, 'user_vehicle_id') and ride.user_vehicle_id:
            ride.vehicle_id = ride.user_vehicle.vehicle_id
            ride.save()


class Migration(migrations.Migration):

    dependencies = [
        ("ridebooking", "0002_alter_user_user_id"),
    ]

    operations = [
        migrations.AddField(
            model_name="ride",
            name="user_vehicle",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                to="ridebooking.uservehicle",
            ),
        ),
        migrations.RunPython(
            migrate_vehicle_to_user_vehicle,
            reverse_migrate_user_vehicle_to_vehicle,
        ),
        migrations.AlterField(
            model_name="ride",
            name="user_vehicle",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                to="ridebooking.uservehicle",
            ),
        ),
        migrations.RemoveField(
            model_name="ride",
            name="vehicle",
        ),
    ] 