from dataclasses import dataclass

@dataclass
class Item:
    no: int
    part_no: str | None
    description: str
    qty: int
    unit: str
    price: float
    total: float