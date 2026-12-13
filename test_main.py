import csv
import os
import tempfile
import unittest

from campaign import Campaign, write_campaign_list
from customer import ClubMember
from main import load_members, load_members_and_rows
from segments import EverydayShopper, BulkShopper, PointCollector, OtherMember


class TestMainCampaign(unittest.TestCase):
    def setUp(self):
        self.everyday = EverydayShopper()
        self.bulk = BulkShopper()
        self.points = PointCollector()
        self.other = OtherMember()
        self.segments = [self.everyday, self.bulk, self.points, self.other]

        self.ingrid = ClubMember("C001", "Ingrid Wallin", "Jönköping", 14, 185.50, 1200)
        self.mohammed = ClubMember("C002", "Mohammed Ali", "Växjö", 2, 1340.00, 860)
        self.stina = ClubMember("C003", "Stina Bergman", "Jönköping", 1, 210.00, 15400)
        self.erik = ClubMember("C004", "Erik Lund", "Växjö", 3, 250.00, 400)

        self.members = [self.ingrid, self.mohammed, self.stina, self.erik]
        self.campaign = Campaign(self.segments, self.members)
        self.campaign.assign_all()

    def test_write_list_for_every_segment(self):
        test_files = {
            self.everyday: ("list_everyday.csv", ["C001"]),
            self.bulk: ("list_bulk.csv", ["C002"]),
            self.points: ("list_points.csv", ["C003"]),
            self.other: ("list_other.csv", ["C004"]),
        }

        with tempfile.TemporaryDirectory() as tmpdir:
            for segment, (filename, expected_ids) in test_files.items():
                filepath = os.path.join(tmpdir, filename)
                seg_members = self.campaign.get_members_in_segment(segment)
                write_campaign_list(seg_members, filepath)

                self.assertTrue(os.path.exists(filepath))
                with open(filepath, newline="", encoding="utf-8") as f:
                    rows = list(csv.reader(f))

                self.assertEqual(rows[0], ["customer_id", "name", "city", "points_balance"])
                written_ids = [row[0] for row in rows[1:]]
                self.assertEqual(written_ids, expected_ids)

    def test_write_campaign_list_missing_folder_does_not_crash(self):
        write_campaign_list([], "folder_that_does_not_exist/test.csv")

    def test_load_members_and_segment_counts_from_csv(self):
        members = load_members("members.csv")
        self.assertEqual(len(members), 13)

        campaign = Campaign(self.segments, members)
        campaign.assign_all()
        counts = campaign.count_per_segment()

        self.assertEqual(counts[self.everyday], 4)
        self.assertEqual(counts[self.bulk], 3)
        self.assertEqual(counts[self.points], 3)
        self.assertEqual(counts[self.other], 3)

    def test_load_members_and_rows_includes_invalid_csv_rows(self):
        members, rows = load_members_and_rows("members.csv")

        self.assertEqual(len(members), 13)
        self.assertEqual(len(rows), 19)
        self.assertEqual(rows[13]["name"], "")
        self.assertEqual(rows[-1]["avg_basket"], "abc")


if __name__ == "__main__":
    unittest.main()

    # skriv: python3 -m unittest -v test_main.py för att testa i terminalen.