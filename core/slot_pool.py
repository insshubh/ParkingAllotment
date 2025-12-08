# core/slot_pool.py
import heapq
from core.config import TOTAL_FLOORS, SECTION_MAP, SLOTS_PER_SECTION

class SlotPool:
    """
    Manages available slots using Min-Heaps.
    Keeps allocation O(log n).
    """

    def __init__(self):
        self._pools = {}   # key => (vehicle type, floor, section): heap of slot numbers
        self._setup_pools()

    def _setup_pools(self):
        """
        Create separate heaps for each floor-section group.
        """
        for section, vtype in SECTION_MAP.items():
            for floor in range(1, TOTAL_FLOORS + 1):
                key = (vtype, floor, section)
                slots = list(range(1, SLOTS_PER_SECTION + 1))
                heapq.heapify(slots)
                self._pools[key] = slots

    def get_slot(self, vehicle_type):
        """
        Returns nearest available slot for the specified vehicle type.
        """
        for section, allowed_type in SECTION_MAP.items():
            if allowed_type != vehicle_type:
                continue

            for floor in range(1, TOTAL_FLOORS + 1):
                pool_key = (vehicle_type, floor, section)
                slot_heap = self._pools[pool_key]

                if slot_heap:
                    slot_number = heapq.heappop(slot_heap)
                    return floor, section, slot_number

        return None  # No slots available

    def release_slot(self, vtype, floor, section, slot_number):
        """
        Returns slot back to heap.
        """
        heapq.heappush(self._pools[(vtype, floor, section)], slot_number)