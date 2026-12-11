# [R5] Inheritance: Custom base exception inheriting from Python's built-in Exception class.
class CentreError(Exception):
    """Base exception for ORIS centre operations."""

    def __init__(self, message):
        super().__init__(message)

# [R5] Inheritance: Child exception class inheriting from CentreError for validation failures.
class ValidateError(CentreError):
    """Raised when input validation fails."""

    def __init__(self, message):
        # [R5] Inheritance: Delegates initialisation of message to parent CentreError.
        super().__init__(message)

# [R5] Inheritance: Child exception class inheriting from CentreError for permission errors.
class AccessDenied(CentreError):
    """Raised when an action is not permitted."""

    def __init__(self, message):
        # [R5] Inheritance: Delegates initialization of message to parent CentreError.
        super().__init__(message)

# [R5] Inheritance: Child exception class inheriting from CentreError for capacity limits.
class CapacityError(CentreError):
    """Raised when capacity limits are exceeded."""

    def __init__(self, message):
        # [R5] Inheritance: Delegates initialization of message to parent CentreError.
        super().__init__(message)
