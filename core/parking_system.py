# core/parking_system.py

from threading import Lock
from core.slot_pool import SlotPool
from core.models import SlotInfo, Token
from core.time_utils import current_time, total_hours
from core.config import PARKING_RATES

class ParkingSystem:
    """
    Main system that controls parking allocation,
    token generation and checkout with payment.
    """

    def __init__(self):
        self._lock = Lock()
        self._slot_pool = SlotPool()

        self._running_token_id = 1
        self._active_tokens = {}
        self._completed_tokens = []

    def create_token(self, vehicle_no, vtype):
        """
        Allocate slot and generate a token.
        """

        with self._lock:
            slot_data = self._slot_pool.get_slot(vtype)
            if not slot_data:
                raise RuntimeError("Parking is full!")

            floor, section, number = slot_data

            slot_info = SlotInfo(
                floor=floor,
                section=section,
                number=number,
                vehicle_type=vtype
            )

            token = Token(
                token_id=self._running_token_id,
                vehicle_no=vehicle_no,
                vehicle_type=vtype,
                slot=slot_info,
                check_in=current_time()
            )

            self._active_tokens[self._running_token_id] = token
            self._running_token_id += 1

            return token

    def checkout_vehicle(self, token_id):
        """
        Complete checkout, calculate payment,
        free slot and generate receipt.
        """

        if token_id not in self._active_tokens:
            raise ValueError("Token not found.")

        token = self._active_tokens[token_id]

        token.check_out = current_time()
        hours = total_hours(token.check_in, token.check_out)

        # Calculate amount
        rate_info = PARKING_RATES[token.vehicle_type]
        amount = rate_info["base"]
        if hours > 1:
            amount += (hours - 1) * rate_info["extra_per_hour"]

        token.amount = amount

        # Free slot in heap
        self._slot_pool.release_slot(
            token.vehicle_type,
            token.slot.floor,
            token.slot.section,
            token.slot.number,
        )

        # Move to history
        del self._active_tokens[token_id]
        self._completed_tokens.append(token)

        return token