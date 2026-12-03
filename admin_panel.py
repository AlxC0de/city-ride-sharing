from classes import (
    Car,
    Scooter,
    find_user,
    find_vehicle_by_id,
    validate_float,
    validate_int,
)

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# Member 5
def view_all_vehicles(vehicles):
    print("\n--- ALL WEHICLES IN FLEET ---")
    if not vehicles:
        print(" No vehicles in the system.")
        return

    print(f"{'ID':<6} | {'Category':<10} | {'Model':<24} | {'Battery':<8} | {'Rate/Min':<10} | {'Extra Spec':<12} | {'Status'}")
    print("-" * 92)

    for v in vehicles:
        if isinstance(v, Scooter):
            category = "Scooter"
            spec = f"{v.max_speed} km/h"
        else:
            category = "Car"
            spec = f"{v.seats} seats"

        print(f"{v.vehicle_id:<6} | {category:<10} | {v.model:<24} | {v.battery:>6.0f}% | ${v.rate_per_min:<9.2f} | {spec:<12} | {v.get_status()}")
    print("-" * 92)


def add_new_vehicle(vehicles):
    print("\n--- ADD NEW VEHICLES ---")
    print("[1] Add Scooter")
    print("[2] Add Car")
    print("[0] Cancel")

    choice = validate_int("Select vehicles type > ", 0, 2)
    if choice == 0:
        return

    while True:
        vehicle_id = validate_int("Enter new unique Vehicle ID > ", 1)
        if find_vehicle_by_id(vehicles, vehicle_id) is not None:
            print("  [!] Thid Vehicle ID already exists. Try another one.")
        else:
            break

    while True:
        model = input("Enter vehicle model name > ").strip()
        if model == "":
            print("  [!] Model name cannot be empty.")
        else:
            break

    rate = validate_float("Enter rate per minute ($0.05 - $10.00) > ", 0.05, 10.0)
    battery = validate_int("Enter initial battery level (1 - 100%) > ", 1, 100)

    if choice == 1:
        max_speed = validate_int("Enter max speed (10 - 80 km/h) > ", 10, 80)
        new_v = Scooter(vehicle_id, model, rate, battery, max_speed)
    else:
        seats = validate_int("Enter number of seats (2 - 8) > ", 2, 8)
        new_v = Car(vehicle_id, model, rate, battery, seats)

    vehicles.append(new_v)
    print(f"  [SUCCESS] {model} (ID: {vehicle_id}) has been added to the fleet!")


def update_vehicle_rate(vehicles):
    print("\n--- UPDATE VEHICLE RATE ---")
    view_all_vehicles(vehicles)
    if not vehicles:
        return

    vehicle_id = validate_int("Enter Vehicle ID to update rate (or 0 to cancel) > ", 0)
    if vehicle_id == 0:
        return

    vehicle = find_vehicle_by_id(vehicles, vehicle_id)
    if vehicle is None:
        print("  [!] Vehicle not found.")
        return

    print(f"Current rate for {vehicle.model}: ${vehicle.rate_per_min:.2f}/min")
    new_rate = validate_float("Enter new rate per minute ($0.05 - $10.00) > ", 0.05, 10.0)
    vehicle.rate_per_min = new_rate
    print(f"  [SUCCESS] Rate updated to ${new_rate:.2f}/min.")


def toggle_maintenance_or_delete(vehicles):
    print("\n--- MAINTENANCE / DELETE VEHICLE ---")
    view_all_vehicles(vehicles)
    if not vehicles:
        return

    vehicle_id = validate_int("Enter Vehicle ID (or 0 to cancel) > ", 0)
    if vehicle_id == 0:
        return

    vehicle = find_vehicle_by_id(vehicles, vehicle_id)
    if vehicle is None:
        print("  [!] Vehicle not found.")
        return

    print(f"Selected: {vehicle.model} (Current status: {vehicle.get_status()})")
    print("[1] Toggle Maintenance Status (Available / In Maintenance)")
    print("[2] Delete Vehicle from System")
    print("[0] Cancel")

    action = validate_int("Choose action > ", 0, 2)
    if action == 0:
        return
    elif action == 1:
        vehicle.is_available = not vehicle.is_available
        print(f"  [SUCCESS] Status updated! New status: {vehicle.get_status()}")
    elif action == 2:
        confirm = input(f"Are you sure you want to delete {vehicle.model}? (y/n) > ").strip().lower()
        if confirm == "y":
            vehicles.remove(vehicle)
            print(f"  [SUCCESS] {vehicle.model} has been deleted.")
        else:
            print("  Deletion cancelled.")


def recharge_vehicles(vehicles):
    print("\n--- RECHARGE VEHICLES ---")
    if not vehicles:
        print("  No vehicles to recharge.")
        return

    print("[1] Recharge ALL vehicles to 100%")
    print("[2] Recharge a single vehicle by ID")
    print("[0] Cancel")

    choice = validate_int("Select option > ", 0, 2)
    if choice == 0:
        return
    elif choice == 1:
        for v in vehicles:
            v.battery = 100.0
        print("  [SUCCESS] All vehicles have been recharged to 100%!")
    elif choice == 2:
        view_all_vehicles(vehicles)
        vehicle_id = validate_int("Enter Vehicle ID to recharge > ", 1)
        vehicle = find_vehicle_by_id(vehicles, vehicle_id)
        if vehicle is None:
            print("  [!] Vehicle not found.")
            return
        vehicle.battery = 100.0
        print(f"  [SUCCESS] {vehicle.model} (ID: {vehicle_id}) is now at 100% battery!")


# Member 7
def admin_login():
    print("\n--- Admin Login ---")
    username = input("Username(or 'b' to back): ")
    if username == "b" or username == "B":
        return False

    password = input("Password: ")
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("Access granted.")
        return True
    else:
        print("Wrong username or password.")
        return False



def admin_menu(vehicles, users, all_orders):
    while True:
        total_revenue = 0.0
        for order in all_orders:
            total_revenue = total_revenue + order["cost"]

        scooters_count = 0
        cars_count = 0
        available_count = 0

        for v in vehicles:
            if isinstance(v, Scooter):
                scooters_count = scooters_count + 1 
            elif isinstance(v, Car):
                cars_count = cars_count + 1

            if v.can_start_ride():
                available_count = available_count + 1

        print("\n===============================")
        print("        ADMIN PANEL        ")
        print("===========================")
        print(f"Revenue: ${total_revenue:.2f} | Orders: {len(all_orders)} | Users : {len(users)}")
        print(f"Fleet :{len(vehicles)} total ({scooters_count} scooters, {cars_count} cars) | Available : {available_count}")
        print("--------------------------------")
        print("[1] View All Vehicles")
        print("[2] Add New Vehicle")
        print("[3] Update Vehicle Rate")
        print("[4] Toggle Maintenance / Delate ")
        print("[5] Recharge Vehicles")
        print("[6] Menage Users ")
        print("[7] Global Orders Report")
        print("[8] Log Out")
        print("--------------------------------")

        choice = validate_int("Choose option >", 1, 8 )

        if choice == 1:
            view_all_vehicles(vehicles)
        elif choice == 2:
            add_new_vehicle(vehicles)
        elif choice == 3:
            update_vehicle_rate(vehicles)
        elif choice == 4:
            toggle_maintenance_or_delete(vehicles)
        elif choice == 5:
            recharge_vehicles(vehicles)
        elif choice == 6:
            manage_users(users)
        elif choice == 7:
            show_global_orders_report(all_orders)
        elif choice == 8:
            print("Logged out. ")
            break
                



def manage_users(users):
    pass


def show_global_orders_report(all_orders):
    pass