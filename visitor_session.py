class VisitorSession:
    ALLOWED_SESSIONS = ["morning", "afternoon"]

    def __init__(self, day, session, places):
        self.day = day
        self.session = session
        self.places = places

    @staticmethod
    def allowed_session(session):
        if not session:
            return False
        return session.strip().lower() in VisitorSession.ALLOWED_SESSIONS

    def validate(self):
        if not self.day:
            return False
        if not VisitorSession.allowed_session(self.session):
            return False
        if self.places < 1 or self.places > 8:
            return False
        return True