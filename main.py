import csv
from campaign import Campaign, write_campaign_list
from customer import ClubMember, InvalidMemberDataError
from segments import EverydayShopper, BulkShopper, PointCollector, OtherMember


def load_members(filename):
    required_columns = [
        "customer_id",
        "name",
        "city",
        "visits_per_month",
        "avg_basket",
        "points_balance",
    ]
    members = []

#     try:
#         with open(filename, newline="", encoding="utf-8-sig") as file:
#             reader = csv.DictReader(file)

#             if reader.fieldnames is None:
#                 raise ValueError("CSV-filen saknar en rubrikrad.")

#             missing_columns = [
#                 column for column in required_columns
#                 if column not in reader.fieldnames
#             ]
#             if missing_columns:
#                 raise ValueError(
#                     "CSV-filen saknar kolumn(er): "
#                     + ", ".join(missing_columns)
#                 )

#             for line_number, row in enumerate(reader, start=2):
#                 try:
#                     members.append(
#                         ClubMember(
#                             row["customer_id"],
#                             row["name"],
#                             row["city"],
#                             row["visits_per_month"],
#                             row["avg_basket"],
#                             row["points_balance"],
#                         )
#                     )
#                 except InvalidMemberDataError as error:
#                     print(f"Rad {line_number}: {error}. Raden hoppas över.")
#     except FileNotFoundError as error:
#         raise FileNotFoundError(
#             f"Filen '{filename}' kunde inte hittas."
#         ) from error
#     except OSError as error:
#         raise OSError(f"Kunde inte läsa filen '{filename}': {error}") from error

#     return members


# ingrid = ClubMember("C001", "Ingrid Wallin", "Jönköping", 14, 185.50, 1200)
# mohammed = ClubMember("C002", "Mohammed Ali", "Växjö", 2, 1340.00, 860)
# stina = ClubMember("C003", "Stina Bergman", "Jönköping", 1, 210.00, 15400)

# print(ingrid)
# print(mohammed)
# print(stina)
# # Test av ogiltig data (steg 3 och 4)
# try:
#     ClubMember("C004", "", "Malmö", 3, 200.0, 100)
# except InvalidMemberDataError as e:
#     print("Fel:", e)

# try:
#     ClubMember("C005", "Test Testsson", "Malmö", -2, 200.0, 100)
# except InvalidMemberDataError as e:
#     print("Fel:", e)

# # Test av kampanj och segment (steg 5 och 6)
# try:
#     members = load_members("members.csv")
# except (FileNotFoundError, ValueError, OSError) as error:
#     print(f"Kunde inte läsa in medlemmar: {error}")
#     raise SystemExit(1)

# Läs in medlemmarna
members = load_members("members.csv")

# Skapa segmenten i rätt ordning
segments = [
    EverydayShopper(),
    BulkShopper(),
    PointCollector(),
    OtherMember()
]


# campaign = Campaign(segments, members)
# campaign.assign_all()
# counts = campaign.count_per_segment()
# print ("Antal per segment:", counts)

# # Test av steg 8: kampanjlistan
# vardag = [ingrid, ClubMember("C004", "Erik Lund", "Växjö", 8, 320.00, 400)]
# storhandlare = [mohammed]

# write_campaign_list(vardag, "kampanj_vardagshandlare.csv")
# write_campaign_list(storhandlare, "kampanj_storhandlare.csv")
# write_campaign_list(vardag, "mapp_som_inte_finns/kampanj.csv")

