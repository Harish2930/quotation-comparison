from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class CellChange:
    sheet: str
    row: int
    cell: str
    column: str
    field: Optional[str]
    original_value: Any
    client_value: Any
    difference: Any
    percentage_change: Optional[float]
    change_type: str