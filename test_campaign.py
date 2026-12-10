import csv
import io
import os
import unittest
from contextlib import redirect_stdout

from campaign import write_campaign_list
from customer import ClubMember


class TestWriteCampaignList(unittest.TestCase):
    """Tests for step 8: writing the campaign list to a CSV file."""

    def setUp(self):
        """Runs BEFORE every test: creates fresh test data."""
        self.filename = "test_output_campaign.csv"
        self.members = [
            ClubMember("C001", "Ingrid Wallin", "Jönköping", 14, 185.50, 1200),
            ClubMember("C002", "Mohammed Ali", "Växjö", 2, 1340.00, 860),
        ]

    def tearDown(self):
        """Runs AFTER every test: removes the test file."""
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def read_rows(self):
        """Helper: reads the written CSV file back as a list of rows."""
        with open(self.filename, newline="", encoding="utf-8") as file:
            return list(csv.reader(file))

    def test_file_is_created(self):
        write_campaign_list(self.members, self.filename)
        self.assertTrue(os.path.exists(self.filename))

    def test_header_row(self):
        write_campaign_list(self.members, self.filename)
        rows = self.read_rows()
        self.assertEqual(rows[0], ["customer_id", "name", "city", "visits_per_month"])

    def test_one_row_per_member(self):
        write_campaign_list(self.members, self.filename)
        rows = self.read_rows()
        self.assertEqual(len(rows), 1 + len(self.members))   # header + members

    def test_member_data_is_correct(self):
        write_campaign_list(self.members, self.filename)
        rows = self.read_rows()
        first = self.members[0]
        self.assertEqual(rows[1][0], first.customer_id)
        self.assertEqual(rows[1][1], first.name)
        self.assertEqual(rows[1][2], "Jönköping")             # å, ä, ö are correct
        self.assertEqual(rows[1][3], str(first.visits_per_month))

    def test_empty_list_gives_only_header(self):
        write_campaign_list([], self.filename)
        rows = self.read_rows()
        self.assertEqual(len(rows), 1)

    def test_invalid_folder_does_not_crash(self):
        bad_filename = "folder_that_does_not_exist/campaign.csv"
        output = io.StringIO()
        with redirect_stdout(output):            # catches what print() writes
            write_campaign_list(self.members, bad_filename)
        self.assertIn("Kunde inte skriva filen", output.getvalue())
        self.assertFalse(os.path.exists(bad_filename))


if __name__ == "__main__":
    unittest.main()

# TEST klistra i terminal (python -m unittest -v test_campaign.py) ( om man vill se i terminal namnet pa testerna)