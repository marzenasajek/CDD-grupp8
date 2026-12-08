from campaign import Campaign
from customer import ClubMember, InvalidMemberDataError
from segments import EverydayShopper, BulkShopper, PointCollector, OtherMember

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

<<<<<<< HEAD
# Test av kampanj och segment (steg 5 och 6)
members = [ingrid, mohammed, stina]

segments = [
    EverydayShopper(),
    BulkShopper (),
    PointCollector(),
    OtherMember(),
]

campaign = Campaign(segments, members)
campaign.assign_all()
counts = campaign.count_per_segment()
print ("Antal per segment:", counts)
=======
# Test av steg 8: kampanjlistan
from campaign import write_campaign_list

vardag = [ingrid, ClubMember("C004", "Erik Lund", "Växjö", 8, 320.00, 400)]
storhandlare = [mohammed]

write_campaign_list(vardag, "kampanj_vardagshandlare.csv")
write_campaign_list(storhandlare, "kampanj_storhandlare.csv")
write_campaign_list(vardag, "mapp_som_inte_finns/kampanj.csv")
>>>>>>> 5ee6e60a7e3ba064dc36ce737df42e96d046fc1a
