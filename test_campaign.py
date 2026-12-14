import csv
import io               #håller testen
import os               #tillgång till mappar
import unittest #modulen
from contextlib import redirect_stdout      #hånger att programet skrivet ut 

from campaign import write_campaign_list #skriver en lista med klubmedlemar till CSV-fil
from customer import ClubMember


class TestWriteCampaignList(unittest.TestCase):
    """Tests for step 8: writing the campaign list to a CSV file."""

    def setUp(self): #används för att skapa testdata innan varje test körs
        """Runs BEFORE every test: creates fresh test data."""
        self.filename = "test_output_campaign.csv"
        self.members = [
            ClubMember("C001", "Ingrid Wallin", "Jönköping", 14, 185.50, 1200),
            ClubMember("C002", "Mohammed Ali", "Växjö", 2, 1340.00, 860),
        ]

    def tearDown(self): #används för att städa upp efter varje test
        """Runs AFTER every test: removes the test file."""
        if os.path.exists(self.filename): 
            os.remove(self.filename)

    def read_rows(self): #används för att läsa tillbaka CSV-filen som en lista med rader
        """Helper: reads the written CSV file back as a list of rows."""
        with open(self.filename, newline="", encoding="utf-8") as file:
            return list(csv.reader(file))

    def test_file_is_created(self):#används för att testa om filen skapas korrekt
        write_campaign_list(self.members, self.filename)
        self.assertTrue(os.path.exists(self.filename))#används för att kontrollera om filen finns

    def test_header_row(self):#används för att testa om header-raden i CSV-filen är korrekt
        write_campaign_list(self.members, self.filename)
        rows = self.read_rows()
        self.assertEqual(rows[0], ["customer_id", "name", "city", "points_balance"])

    def test_one_row_per_member(self): #används för att testa om varje medlem har en rad i CSV-filen
        write_campaign_list(self.members, self.filename)
        rows = self.read_rows()
        self.assertEqual(len(rows), 1 + len(self.members))   # header + members

    def test_member_data_is_correct(self): #används för att testa om data för varje medlem är korrekt i CSV-filen
        write_campaign_list(self.members, self.filename)
        rows = self.read_rows()   #åtgärd att läsa kroden
        first = self.members[0]
        self.assertEqual(rows[1][0], first.customer_id)
        self.assertEqual(rows[1][1], first.name)                #att kontrollerar likhet ,ab lika varanda
        self.assertEqual(rows[1][2], "Jönköping")             # å, ä, ö are correct
        self.assertEqual(rows[1][3], str(first.points_balance))

    def test_empty_list_gives_only_header(self): #används för att testa om en tom lista ger endast header-raden i CSV-filen
        write_campaign_list([], self.filename)
        rows = self.read_rows()
        self.assertEqual(len(rows), 1)

    def test_invalid_folder_does_not_crash(self): #används för att testa om ett ogiltigt mappnamn inte kraschar programmet
        bad_filename = "folder_that_does_not_exist/campaign.csv" # ange ett ogiltigt mappnamn
        output = io.StringIO() # skapar en sträng som kan användas för att fånga utskrifter
        with redirect_stdout(output):            # det skriver print() i terminal 
            write_campaign_list(self.members, bad_filename) 
        self.assertIn("Kunde inte skriva filen", output.getvalue())
        self.assertFalse(os.path.exists(bad_filename))


if __name__ == "__main__": #används för att köra testerna om filen körs direkt
    unittest.main() #används för att köra alla tester i filen

# TEST klistra i terminal python -m unittest -v test_campaign.py