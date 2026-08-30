from typing import Any
from openpyxl.utils import get_column_letter

from models.comparison import CellChange


def calculate_difference(old: Any, new: Any):

    if (
        isinstance(old, (int, float))
        and isinstance(new, (int, float))
    ):

        difference = new - old

        if old != 0:
            percentage = (difference / old) * 100
        else:
            percentage = None

        return difference, percentage

    return None, None


def compare_sheets(
    original_sheet,
    client_sheet,
    sheet_name: str
):

    changes = []

    max_row = max(
        original_sheet.max_row,
        client_sheet.max_row
    )

    max_column = max(
        original_sheet.max_column,
        client_sheet.max_column
    )

    for row in range(1, max_row + 1):

        for column in range(1, max_column + 1):

            original_cell = original_sheet.cell(
                row=row,
                column=column
            )

            client_cell = client_sheet.cell(
                row=row,
                column=column
            )

            old_value = original_cell.value
            new_value = client_cell.value

            if old_value == new_value:
                continue

            difference, percentage = calculate_difference(
                old_value,
                new_value
            )

            if old_value is None and new_value is not None:

                change_type = "ADDED"

            elif old_value is not None and new_value is None:

                change_type = "REMOVED"

            else:

                change_type = "MODIFIED"

            changes.append(
                CellChange(
                    sheet=sheet_name,
                    row=row,
                    cell=client_cell.coordinate,
                    column=get_column_letter(column),
                    field=None,
                    original_value=old_value,
                    client_value=new_value,
                    difference=difference,
                    percentage_change=percentage,
                    change_type=change_type
                )
            )

    return changes