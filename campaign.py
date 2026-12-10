class Campaign:
    def __init__(self, segments, members=None):
        self.segments = list(segments)
        self.members = list(members) if members is not None else []
        self._by_segment = {segment: [] for segment in self.segments}

    def assign_customer(self,customer):
        """Returnerar det första segment där matches (customer) är True. """
        for segment in self.segments:
            if segment.matches (customer):
                return segment
        return None

    def assign_all(self, members=None):
        """Placerar alla medlemmar i varsitt segment (första träffen vinner). """
        if members is not None:
            self.members = list(members)
        self._by_segment = {segment: [] for segment in self.segments}
        for customer in self.members:
            matched = self.assign_customer(customer)
            if matched is not None:
                self._by_segment[matched].append(customer)

    def get_members_in_segment(self, segment):
        """ Returnerar medlemmarna som hamnat i ett valt segment."""
        return list(self._by_segment.get(segment,[]))

    def count_per_segment(self):
        """Returnerar antal medlemmar per segment i segmentens ordning."""
        return {segment: len(self._by_segment[segment]) for segment in self.segments}

#steg 8 Skriv kampanjlistan
import csv


def write_campaign_list(members, filename):
    """Skriver en CSV-fil med medlemmar i kampanjen."""
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['customer_id', 'name', 'city', 'points_balance'])
            for member in members:
                writer.writerow([member.customer_id, member.name, member.city, member.points_balance])
        print(f"Kampanjlistan har skrivits till filen {filename} ({len(members)} medlemmar).")
    except OSError as e:
        print(f"Kunde inte skriva filen {filename}: {e}")

if __name__ == "__main__":
    # enkel test som testar detta file 
    class TestMember:
        def __init__(self, customer_id, name, city, points_balance):
            self.customer_id = customer_id
            self.name = name
            self.city = city
            self.points_balance = points_balance

    test_members = [
        TestMember("M001", "Anna Holm", "Malmö", 8),
        TestMember("M002", "Erik Lind", "Lund", 3),
        TestMember("M003", "Sara Nilsson", "Göteborg", 12),
    ]
 # test av att skriva till en mapp som finns och inte finns
<<<<<<< HEAD
# två alternativ 
print("--- Test 1: normal save ---")
write_campaign_list(test_members, "test_campaign.csv")

# print("--- Test 2: save fails (folder does not exist) ---")
=======
    # två alternativ 
#print("--- Test 1: normal save ---")
#write_campaign_list(test_members, "test_campaign.csv")

#print("--- Test 2: save fails (folder does not exist) ---")
>>>>>>> 24cc7c9e59f21056e44db9fa25de5859b731ef12
#write_campaign_list(test_members, "no_such_folder/test_campaign.csv")
 #"""