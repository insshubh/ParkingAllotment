# main.py

from core.parking_system import ParkingSystem
from core.config import PARKING_RATES

def display_welcome():
    print("\n==============================")
    print("   WELCOME TO ELITE PARKING")
    print("==============================\n")

def select_vehicle_type():
    print("Select Vehicle Type:")
    print("1. Car")
    print("2. Bike")

    choice = int(input("Enter choice: "))

    return "CAR" if choice == 1 else "BIKE"

def main():
    system = ParkingSystem()
    display_welcome()

    while True:
        print("1. Park Vehicle")
        print("2. Checkout Vehicle")
        print("3. Exit")
        option = input("Enter option: ").strip()

        if option == "1":
            vtype = select_vehicle_type()

            print(f"Base Price for {vtype}: ₹{PARKING_RATES[vtype]['base']}")

            vehicle_no = input("Enter Vehicle Number: ").strip().upper()

            try:
                token = system.create_token(vehicle_no, vtype)
                slot = token.slot

                print("\n--- TOKEN DETAILS ---")
                print(f"Token ID : {token.token_id}")
                print(f"Vehicle  : {token.vehicle_no}")
                print(f"Slot     : Floor {slot.floor} | Section {slot.section} | {slot.number}")
                print(f"Check-In : {token.check_in}")
                print("---------------------\n")
            except Exception as e:
                print("Error:", e)

        elif option == "2":
            token_id = int(input("Enter Token ID: "))

            try:
                receipt = system.checkout_vehicle(token_id)

                print("\n--- PAYMENT RECEIPT ---")
                print(f"Vehicle       : {receipt.vehicle_no}")
                print(f"Check-in Time : {receipt.check_in}")
                print(f"Check-out     : {receipt.check_out}")
                print(f"Amount        : ₹{receipt.amount}")

                print("\nSelect Payment Mode:")
                print("1. Cash\n2. Online\n3. Card")
                input("Choose: ")

                print("\nThank you for using Elite Parking!\n")
            except Exception as e:
                print("Error:", e)

        elif option == "3":
            print("\nGoodbye! Have a safe drive.\n")
            break

        else:
            print("Invalid option.\n")

if __name__ == "__main__":
    main()

