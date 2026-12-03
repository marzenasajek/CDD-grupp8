
class ClubMember:
    def __init__(self, customer_id, name, city,
                 visits_per_month, avg_basket, points_balance):

        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.visits_per_month = visits_per_month
        self.avg_basket = avg_basket
        self.points_balance = points_balance

    def __str__(self):
        return f"{self.customer_id}, {self.name}, {self.city}"

    
from customer import ClubMember

# Skapa tre medlemmar
member1 = ClubMember("C001", "Ingrid Wallin", "Jonkoping", 14, 185.50, 1200)

member2 = ClubMember("C002", "Mohammed Ali", "Vaxjo", 2, 1340.00, 860)

member3 = ClubMember("C003", "Stina Bergman", "Jonkoping", 1, 210.00, 15400)

# Skriv ut medlemmarna
print("daata gfdkflödkfölsköflsföldks")
print("daata gfdkflödkfölsköflsföldks")
print("daata gfdkflödkfölsköflsföldks")
print(member1)
print(member2)
print(member3)
print("daata gfdkflödkfölsköflsföldks")

