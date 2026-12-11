from dataclasses import dataclass
from centre_error import ValidateError


@dataclass
class VisitorSession: #[R1] Classes & objects 
    """Represents a visitor's booked session at the rehabilitation centre.""" #[R10] Code organisation 

    day: str
    session: str
    places: int

    def __post_init__(self):#[R2] Constructors & state #[R8] Exception handling 
        self.validate()

    @staticmethod#[R7] Class & static methods 

    def allowed_sessions():
        return [
            "Morning conservation talk",
            "Afternoon education walk"
        ]

    def validate(self):#[R8] Exception handling 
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
