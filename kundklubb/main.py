from customer import ClubMember, InvalidMemberDataError

ingrid = ClubMember("C001", "Ingrid Wallin", "Jönköping", 14, 185.50, 1200)
mohammed = ClubMember("C002", "Mohammed Ali", "Växjö", 2, 1340.00, 860)
stina = ClubMember("C003", "Stina Bergman", "Jönköping", 1, 210.00, 15400)

print(ingrid)
print(mohammed)
print(stina)
# Test av ogiltig data (steg 3 och 4)
try:
    ClubMember("C004", "", "Malmö", 3, 200.0, 100)
except InvalidMemberDataError as e:
    print("Fel:", e)

try:
    ClubMember("C005", "Test Testsson", "Malmö", -2, 200.0, 100)
except InvalidMemberDataError as e:
    print("Fel:", e)