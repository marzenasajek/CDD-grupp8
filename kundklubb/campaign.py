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
