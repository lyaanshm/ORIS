from dataclasses import dataclass
from centre_error import ValidateError


@dataclass
class VisitorSession:
    """Represents a visitor's booked session at the rehabilitation centre."""
    day: str
    session: str
    places: int

    def __post_init__(self):
        self.validate()

    # [R7] Static Method: Returns valid visitor session options without requiring instance or class state.
    @staticmethod
    def allowed_sessions():
        return [
            "Morning conservation talk",
            "Afternoon education walk"
        ]

    def validate(self):
        if not isinstance(self.day, str) or not self.day.strip():
            raise ValidateError("Day cannot be empty.")

        if self.session not in self.allowed_sessions():
            raise ValidateError("Choose a valid session.")

        if (
            not isinstance(self.places, int)
            or isinstance(self.places, bool)
            or self.places < 1
            or self.places > 8
        ):
            raise ValidateError("Choose 1 to 8 places.")

        return True
