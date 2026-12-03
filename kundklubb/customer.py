class ClubMember:
    def __init__(self, customer_id, name, city, visits_per_month, avg_basket, points_balance):

        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.visits_per_month = visits_per_month
        self.avg_basket = avg_basket
        self.points = points_balance
    def __str__(self):
       return f"Customer ID: {self.customer_id}, Name: {self.name}, City: {self.city}, Visits per Month: {self.visits_per_month}, Average Basket: {self.avg_basket}, Points Balance: {self.points}"
     