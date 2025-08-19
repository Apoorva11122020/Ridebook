from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.user_storage_implementation import UserStorageImplementation
from ridebooking.presenters.user_presenter import UserPresenter
from ridebooking.interactors.refresh_token_interactor import RefreshTokenInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}
    validated_data = kwargs.get("validated_data") or {}

    # Use request_data directly if validated_data is empty
    if not validated_data:
        refresh_token = body.get('refresh_token', '')
    else:
        refresh_token = validated_data.get('refresh_token', '')

    storage = UserStorageImplementation()
    presenter = UserPresenter()
    interactor = RefreshTokenInteractor(user_storage=storage)

    return interactor.refresh_token_wrapper(
        refresh_token=refresh_token,
        presenter=presenter
    )