# matches(self, member) säger till att varje segment behöver kunna kontrollera 
# om en medlem uppfyller just dess kriterier.
# Till exempel:
# - EverydayShopper kontrollerar antal butiksbesök.
# - BulkShopper kontrollerar genomsnittligt köpbelopp.
# - PointCollector kontrollerar poängsaldo.
# - OtherMember fångar upp alla som inte passar i de andra segmenten.

class Segment:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def matches(self, customer):
        raise NotImplementedError("Subclasses must implement matches().")


class EverydayShopper(Segment):
    min_visits = 8

    def __init__(self):
        super().__init__(
            "Vardagshandlare",
            f"Minst {self.min_visits} besök per månad.",
        )

    def matches(self, customer):
        return customer.visits_per_month >= self.min_visits


class BulkShopper(Segment):
    min_avg_basket = 800

    def __init__(self):
        super().__init__(
            "Storhandlare",
            f"Genomsnittligt köp på minst {self.min_avg_basket} kronor.",
        )

    def matches(self, customer):
        return customer.avg_basket >= self.min_avg_basket


class PointCollector(Segment):
    min_points = 5000

    def __init__(self):
        super().__init__(
            "Poängsamlare",
            f"Minst {self.min_points} poäng.",
        )

    def matches(self, customer):
        return customer.points_balance >= self.min_points


class OtherMember(Segment):
    def __init__(self):
        super().__init__(
            "Övriga",
            "Medlemmar som inte matchar något tidigare segment.",
        )

    def matches(self, customer):
        return True


    