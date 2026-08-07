from dataclasses import dataclass
from typing import List
from models.item import Item

@dataclass
class Quotation:
    vendor: str | None
    quotation_no: str | None
    date: str | None
    subtotal: float | None
    vat: float | None
    total: float | None
    items: List[Item]