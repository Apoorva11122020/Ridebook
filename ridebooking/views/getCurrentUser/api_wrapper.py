from django.template.base import kwarg_re
from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ridebooking.storages.user_storage_implementation import UserStorageImplementation
from ridebooking.presenters.user_presenter import UserPresenter
from ridebooking.interactors.get_current_user_interactor import GetCurrentUserInteractor

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    user_id = str(kwargs["user"].user_id)
    storage = UserStorageImplementation()
    presenter = UserPresenter()
    interactor = GetCurrentUserInteractor(storage=storage)

    return interactor.get_current_user_wrapper(
        user_id=user_id, presenter=presenter)