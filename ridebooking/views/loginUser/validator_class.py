from dsu.dsu_gen.openapi.decorator.interface_decorator \
    import ValidatorAbstractClass


class ValidatorClass(ValidatorAbstractClass):
    def __init__(self, *args, **kwargs):
        self.request_data = kwargs['request_data']
        self.user = kwargs['user']
        self.user_dto = kwargs['user_dto']
        self.access_token = kwargs['access_token']

    def validate_required_fields(self):
        """
        Validate that all required fields are present
        """
        required_fields = ['email', 'password']
        for field in required_fields:
            if field not in self.request_data or not self.request_data[field]:
                return False
        return True

    def validate(self):
        """
        A wrapper function that calls all the validations and sends back
        necessary data.
        :return: A dictionary with values that are to be carry-forwarded to
        api_wrapper.
        """
        dict_ = dict()
        dict_['email'] = self.request_data.get('email', '')
        dict_['password'] = self.request_data.get('password', '')
        return dict_
