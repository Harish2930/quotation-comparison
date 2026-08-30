from pathlib import Path

from excel.reader import load_workbook_file
from excel.matcher import match_sheets
from excel.comparator import compare_sheets


ORIGINAL_FILE = "input/original.xlsx"
CLIENT_FILE = "input/client.xlsx"


def main():

    print("=" * 60)
    print("       QUOTATION COMPARISON ENGINE")
    print("=" * 60)

    print("\nLoading original quotation...")

    original_wb = load_workbook_file(
        ORIGINAL_FILE
    )

    print(
        f"✓ Loaded {len(original_wb.sheetnames)} sheets"
    )

    print("\nLoading client quotation...")

    client_wb = load_workbook_file(
        CLIENT_FILE
    )

    print(
        f"✓ Loaded {len(client_wb.sheetnames)} sheets"
    )

    print("\nMatching sheets...")

    sheet_result = match_sheets(
        original_wb,
        client_wb
    )

    print(
        f"✓ Matched sheets: "
        f"{len(sheet_result['matches'])}"
    )

    if sheet_result["original_only"]:

        print(
            "\nSheets only in original:"
        )

        for sheet in sheet_result["original_only"]:
            print(f"  - {sheet}")

    if sheet_result["client_only"]:

        print(
            "\nSheets only in client:"
        )

        for sheet in sheet_result["client_only"]:
            print(f"  - {sheet}")

    all_changes = []

    print("\nComparing sheets...")

    for match in sheet_result["matches"]:

        original_sheet = original_wb[
            match["original_sheet"]
        ]

        client_sheet = client_wb[
            match["client_sheet"]
        ]

        print(
            f"  Comparing: "
            f"{match['original_sheet']} "
            f"↔ "
            f"{match['client_sheet']}"
        )

        changes = compare_sheets(
            original_sheet,
            client_sheet,
            match["original_sheet"]
        )

        all_changes.extend(changes)

        print(
            f"    Changes found: {len(changes)}"
        )

    print("\n" + "=" * 60)

    print(
        f"TOTAL CHANGES: {len(all_changes)}"
    )

    print("=" * 60)

    print("\nDetailed changes:\n")

    for change in all_changes:

        print(
            f"{change.sheet} | "
            f"Row {change.row} | "
            f"{change.cell} | "
            f"{change.change_type}"
        )

        print(
            f"    Original: {change.original_value}"
        )

        print(
            f"    Client:   {change.client_value}"
        )

        if change.difference is not None:

            print(
                f"    Difference: "
                f"{change.difference}"
            )

        print()


if __name__ == "__main__":
    main()