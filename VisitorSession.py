@dataclass
class VisitorSession:
    day: str
    session: str
    places: int
    @staticmethod
    def allowed_sessions(): return ['Morning conservation talk','Afternoon education walk']
    def validate(self):
        validate_day(self.day)
        if self.session not in self.allowed_sessions(): raise ValidationError('Choose a valid session')
        if self.places < 1 or self.places > 8: raise ValidationError('Choose 1–8 places')