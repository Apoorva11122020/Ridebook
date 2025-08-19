from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.user_storage_implementation import UserStorageImplementation
from ridebooking.presenters.user_presenter import UserPresenter
from ridebooking.interactors.login_user_interactor import LoginUserInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}
    validated_data = kwargs.get("validated_data") or {}

    # Use request_data directly if validated_data is empty
    if not validated_data:
        email = body.get('email', '')
        password = body.get('password', '')
    else:
        email = validated_data.get('email', '')
        password = validated_data.get('password', '')

    storage = UserStorageImplementation()
    presenter = UserPresenter()
    interactor = LoginUserInteractor(user_storage=storage)

    return interactor.login_user_wrapper(
        email=email,
        password=password,
        presenter=presenter
    )