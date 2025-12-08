# core/config.py

# Total floors available in the building
TOTAL_FLOORS = 10

# Slot count for every section
SLOTS_PER_SECTION = 99

# Section -> Vehicle type mapping
SECTION_MAP = {
    "A": "CAR",
    "B": "CAR",
    "C": "CAR",
    "D": "BIKE",
    "E": "BIKE"
}

# Parking charges
PARKING_RATES = {
    "CAR": {
        "base": 50,
        "extra_per_hour": 30
    },
    "BIKE": {
        "base": 20,
        "extra_per_hour": 10
    }
}