# Steg 4: Ert eget undantag (lektion 10)
# Skapa InvalidMemberDataError som ärver från Exception.
class InvalidMemberDataError(Exception):
    """Kastas när medlemsdata är ogiltig."""


def _to_int(field_name, value):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise InvalidMemberDataError(f"{field_name}: måste vara ett heltal.")
    try:
        return int(value)
    except ValueError as exc:
        raise InvalidMemberDataError(f"{field_name}: '{value}' är inte ett giltigt heltal.") from exc


def _to_float(field_name, value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvalidMemberDataError(f"{field_name}: måste vara ett tal.")
    try:
        return float(value)
    except ValueError as exc:
        raise InvalidMemberDataError(f"{field_name}: '{value}' är inte ett giltigt tal.") from exc

class ClubMember:
    def __init__(self, customer_id, name, city, visits_per_month, avg_basket, points_balance):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.visits_per_month = visits_per_month
        self.avg_basket = avg_basket
        self.points_balance = points_balance

    def __str__(self):
        return f"{self.customer_id} | {self.name} | {self.city}"

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        if not isinstance(value, str) or value.strip() == "":
            raise ValueError("customer ID kan inte vara tom")
        self._customer_id = value.strip()

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or value.strip() == "":
            raise ValueError("namn kan inte vara tomt")
        self._name = value.strip()

    @property
    def visits_per_month(self):
        return self._visits_per_month

    @visits_per_month.setter
    def visits_per_month(self, value):
        if value <= 0:
            raise ValueError("besök per månad kan inte vara negativt")
        self._visits_per_month = value

    @property
    def avg_basket(self):
        return self._avg_basket
    @avg_basket.setter
    def avg_basket(self, value):
        if value <= 0:
            raise ValueError("genomsnittlig korg kan inte vara negativt")
        self._avg_basket = value

    @property
    def points_balance(self):
        return self._points_balance
    @points_balance.setter
    def points_balance(self, value):
        if value < 0:
            raise ValueError("poängsaldo kan inte vara negativt")
        self._points_balance = value

#city behövs inte,läs instruktionerna 

def __str__(self):
        return (f"{self.customer_id}: {self.name}, {self.visits_per_month} besök/mån, "
                f"{self.points_balance} poäng, snittkorg {self.avg_basket:.2f} kr")


