from dataclasses import dataclass


class CentreError(Exception):
    """Base error for ORIS centre operations."""


class ValidateError(CentreError):
    """Raised when input validation fails."""


def validate_day(day: str) -> None:
    if not isinstance(day, str) or not day.strip():
        raise ValidateError("Day cannot be empty.")


@dataclass
class VisitorSession:
    day: str
    session: str
    places: int

    def __post_init__(self) -> None:
        self.validate()

    @staticmethod
    def allowed_sessions() -> list[str]:
        return [
            "Morning conservation talk",
            "Afternoon education walk",
        ]

    def validate(self) -> bool:
        validate_day(self.day)

        if self.session not in self.allowed_sessions():
            raise ValidateError("Choose a valid session")

        if (
            not isinstance(self.places, int)
            or isinstance(self.places, bool)
            or self.places < 1
            or self.places > 8
        ):
            raise ValidateError("Choose 1–8 places")

        return True