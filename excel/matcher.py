def normalize_sheet_name(name: str) -> str:
    """
    Normalize sheet names so that equivalent sheets
    can be matched even if prefixes differ.
    """

    name = name.strip().lower()

    prefixes = [
        "returned - ",
        "return - ",
        "client - ",
        "client_",
    ]

    for prefix in prefixes:
        if name.startswith(prefix):
            name = name[len(prefix):]

    return name.strip()


def match_sheets(original_workbook, client_workbook):

    original_sheets = {
        normalize_sheet_name(name): name
        for name in original_workbook.sheetnames
    }

    client_sheets = {
        normalize_sheet_name(name): name
        for name in client_workbook.sheetnames
    }

    matches = []

    for normalized_name in sorted(
        original_sheets.keys() & client_sheets.keys()
    ):

        matches.append({
            "normalized_name": normalized_name,
            "original_sheet": original_sheets[normalized_name],
            "client_sheet": client_sheets[normalized_name],
        })

    original_only = sorted(
        original_sheets.keys() - client_sheets.keys()
    )

    client_only = sorted(
        client_sheets.keys() - original_sheets.keys()
    )

    return {
        "matches": matches,
        "original_only": original_only,
        "client_only": client_only,
    }