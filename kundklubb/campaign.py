#steg 8 Skriv kampanjlistan
import csv
from fileinput import filename
from fileinput import filename

def write_campaign_list(members, filename):
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['customer_id', 'name', 'city', 'points_balance'])
            for member in members:
                writer.writerow([member.customer_id, member.name, member.city, member.points_balance])
        print(f"Kampanjlistan har skrivits till filen {filename}({len(members)} medlemmar).")
    except OSError as e:
        print(f"Kunde inte skriva filen {filename}: {e}")

