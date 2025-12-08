# core/models.py

from dataclasses import dataclass
from datetime import datetime

@dataclass
class SlotInfo:
    floor: int
    section: str
    number: int
    vehicle_type: str

@dataclass
class Token:
    token_id: int
    vehicle_no: str
    vehicle_type: str
    slot: SlotInfo
    check_in: datetime
    check_out: datetime = None
    amount: int = None