class VisitPolicy:
    CAPACITY = 20

    @classmethod
    def check_capacity(cls, booked, places):
        if booked < 0 or places <= 0:
            return False
        return (booked + places) <= cls.CAPACITY