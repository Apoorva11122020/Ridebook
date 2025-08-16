class PostNotFoundException(Exception):
    """Raised when a User or Post resource is not found."""
    pass

class InvalidPostDataException(Exception):
    """Raised when input data for creating a post is invalid."""
    pass

class InvalidCommentDataException(Exception):
    pass

class InvalidPostId(Exception):
    pass

class InvalidUserId(Exception):
    pass


