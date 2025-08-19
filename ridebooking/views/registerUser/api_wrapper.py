from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.user_storage_implementation import UserStorageImplementation
from ridebooking.presenters.user_presenter import UserPresenter
from ridebooking.interactors.register_user_interactor import RegisterUserInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}

    name = body['name']
    email = body['email']
    password = body['password']

    storage = UserStorageImplementation()
    presenter = UserPresenter()
    interactor = RegisterUserInteractor(user_storage=storage)

    return interactor.register_user_wrapper(
        name=name, email=email, password=password,
        presenter=presenter
    )
