class CentreError(Exception):
    """Base exception for ORIS centre operations."""


class ValidateError(CentreError):
    """Raised when input or state validation fails."""


class AccessDenied(CentreError):
    """Raised when an action or resource is not permitted."""


class CapacityError(CentreError):
    """Raised when capacity limits are exceeded."""