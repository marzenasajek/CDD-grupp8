import csv
from campaign import Campaign, write_campaign_list
from customer import ClubMember, InvalidMemberDataError
from segments import EverydayShopper, BulkShopper, PointCollector, OtherMember


def load_members_and_rows(filename):
    required_columns = [
        "customer_id",
        "name",
        "city",
        "visits_per_month",
        "avg_basket",
        "points_balance",
    ]
    members = []
    rows = []
    try:
        with open(filename, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                raise ValueError("CSV-filen saknar en rubrikrad.")

            missing_columns = [
                column for column in required_columns
                if column not in reader.fieldnames
            ]
            if missing_columns:
                raise ValueError(
                    "CSV-filen saknar kolumn(er): "
                    + ", ".join(missing_columns)
                )

            for line_number, row in enumerate(reader, start=2):
                rows.append(row)
                try:
                    members.append(
                        ClubMember(
                            row["customer_id"],
                            row["name"],
                            row["city"],
                            row["visits_per_month"],
                            row["avg_basket"],
                            row["points_balance"],
                        )
                    )
                except InvalidMemberDataError as error:
                    print(f"Rad {line_number}: {error}. Raden hoppas över.")
    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"Filen '{filename}' kunde inte hittas."
        ) from error
    except OSError as error:
        raise OSError(f"Kunde inte läsa filen '{filename}': {error}") from error
    return members, rows


def load_members(filename):
    members, _ = load_members_and_rows(filename)
    return members


def run_initial_tests():
    """Kör de manuella testerna från steg 1–4."""
    ingrid = ClubMember("C001", "Ingrid Wallin", "Jönköping", 14, 185.50, 1200)
    mohammed = ClubMember("C002", "Mohammed Ali", "Växjö", 2, 1340.00, 860)
    stina = ClubMember("C003", "Stina Bergman", "Jönköping", 1, 210.00, 15400)

    print(ingrid)
    print(mohammed)
    print(stina)

    try:
        ClubMember("C004", "", "Malmö", 3, 200.0, 100)
    except InvalidMemberDataError as e:
        print("Fel:", e)

    try:
        ClubMember("C005", "Test Testsson", "Malmö", -2, 200.0, 100)
    except InvalidMemberDataError as e:
        print("Fel:", e)


def choose_segment(segments):
    """Låter användaren välja ett segment i listan."""
    print("\nVälj segment:")
    for index, segment in enumerate(segments, start=1):
        print(f"{index}. {segment.__class__.__name__}")

    choice = input("Ange siffra: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(segments):
        return segments[int(choice) - 1]

    print("Ogiltigt val.")
    return None


def main():
    run_initial_tests()

    # Skapa segmenten i rätt prioritetsordning
    segments = [
        EverydayShopper(),
        BulkShopper(),
        PointCollector(),
        OtherMember(),
    ]
    campaign = Campaign(segments)

    while True:
        print("\n--- KUNDKLUBB MENY ---")
        print("1. Läs in medlemmar från CSV-fil")
        print("2. Visa antal per segment")
        print("3. Lista medlemmar i ett segment")
        print("4. Skriv kampanjlista till CSV för ett segment")
        print("5. Avsluta")

        choice = input("Välj ett alternativ (1-5): ").strip()

        if choice == "1":
            filename = input("Filnamn (tryck Enter för 'members.csv'): ").strip() or "members.csv"
            try:
                members, rows = load_members_and_rows(filename)
                campaign.assign_all(members)
                print(f"Inlästa och sorterade medlemmar ({len(members)} st).")
                columns = [
                    "customer_id",
                    "name",
                    "city",
                    "visits_per_month",
                    "avg_basket",
                    "points_balance",
                ]
                invalid_count = len(rows) - len(members)
                print(
                    f"\nAlla rader från CSV-filen ({len(rows)} st: "
                    f"{len(members)} giltiga, {invalid_count} ogiltiga):"
                )
                print(" | ".join(columns))
                for row in rows:
                    print(" | ".join(row.get(column, "") or "" for column in columns))
            except (FileNotFoundError, ValueError, OSError) as error:
                print(f"Kunde inte läsa in medlemmar: {error}")

        elif choice == "2":
            counts = campaign.count_per_segment()
            print("\nAntal per segment:")
            for segment, count in counts.items():
                print(f"- {segment.__class__.__name__}: {count}")

        elif choice == "3":
            selected = choose_segment(segments)
            if selected is not None:
                seg_members = campaign.get_members_in_segment(selected)
                print(f"\nMedlemmar i {selected.__class__.__name__} ({len(seg_members)} st):")
                for member in seg_members:
                    print(f"- {member}")

        elif choice == "4":
            selected = choose_segment(segments)
            if selected is not None:
                seg_members = campaign.get_members_in_segment(selected)
                default_out = f"kampanj_{selected.__class__.__name__.lower()}.csv"
                out_file = input(f"Filnamn att spara till (Enter för '{default_out}'): ").strip() or default_out
                write_campaign_list(seg_members, out_file)

        elif choice == "5":
            print("Avslutar programmet.")
            break

        else:
            print("Ogiltigt menyval, välj 1-5.")


if __name__ == "__main__":
    main()