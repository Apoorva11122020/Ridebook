from django.apps import AppConfig


class RidebookingAppConfig(AppConfig):
    name = "ridebooking"

    def ready(self):
        from ridebooking import signals # pylint: disable=unused-variable
