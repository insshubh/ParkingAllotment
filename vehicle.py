class Vehicle:
    counter = 0
    store = set()

    def __init__(self, vehicle_id, vehicle_type, vehicle_number):
        self.vehicle_id = Vehicle.counter
        Vehicle.counter += 1
        self.vehicle_type = vehicle_type
        self.vehicle_number = vehicle_number
        Vehicle.store.add(self)

    def display_info(self):
        return f"Vehicle ID: {self.vehicle_id}, Type: {self.vehicle_type}, Number: {self.vehicle_number}"
    
    def show_store(self):
        return Vehicle.store
    