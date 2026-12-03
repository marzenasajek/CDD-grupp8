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