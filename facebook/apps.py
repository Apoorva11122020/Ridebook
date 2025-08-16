from django.apps import AppConfig


class FacebookAppConfig(AppConfig):
    name = "facebook"

    def ready(self):
        from facebook import signals # pylint: disable=unused-variable
