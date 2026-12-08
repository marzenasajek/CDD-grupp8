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
from fileinput import filename
from fileinput import filename

def write_campaign_list(members, filename):
    #pass använder vi när vi inte vill skriva någon kod än, men vill att programmet ska fungera
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['customer_id', 'name', 'city', 'visits_per_month'])
            for member in members:
                writer.writerow([member.customer_id, member.name, member.city, member.visits_per_month,])
        print(f"Kampanjlistan har skrivits till filen {filename}({len(members)} medlemmar).")
    except OSError as e:
        print(f"Kunde inte skriva filen {filename}: {e}")
