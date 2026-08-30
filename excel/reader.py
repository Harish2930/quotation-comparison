from openpyxl import load_workbook


def load_workbook_file(file_path: str):
    """
    Load an Excel workbook.

    data_only=False ensures formulas are preserved.
    """

    return load_workbook(
        filename=file_path,
        data_only=False
    )


def get_sheet_names(workbook):
    """
    Return all worksheet names.
    """

    return workbook.sheetnames