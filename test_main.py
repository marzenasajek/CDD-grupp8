#steg 2
from campaign import write_campaign_list
# campaign = ... (skapas och fylls av koden från steg 6-7)
test_files = {
    "Vardagshandlare": "list_everyday.csv",
    "Storhandlare": "list_bulk.csv",
    "Poängsamlare": "list_points.csv",
    "Övriga": "list_other.csv",
}
# Test 1: write a list for every segment
for segment_name, filename in test_files.items():
    members = campaign.members_in_segment(segment_name)
    write_campaign_list(members, filename)
# Test 2: the except block works (the folder does not exist)
write_campaign_list([], "folder_that_does_not_exist/test.csv")
# TEST klistra i terminal (python -m unittest -v test_main.py) ( om man vill se i terminal namnet pa testerna)