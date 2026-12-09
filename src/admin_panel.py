from classes import (
    Car,
    Scooter,
    find_user,
    find_vehicle_by_id,
    validate_float,
    validate_int,
    print_green,
    print_red,
    print_blue
)
import time

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# Member 5 (Abidjanov Muhammad Ali)
def view_all_vehicles(vehicles):
    """
    Shows a table of all vehicles in the fleet
    with their details and current status.
    """
    print_blue("\n--- ALL WEHICLES IN FLEET ---")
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
    """
    Asks for vehicle details and adds a new Scooter
    or Car to the fleet list.
    """
    print_blue("\n--- ADD NEW VEHICLES ---")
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
    print_green(f"  [SUCCESS] {model} (ID: {vehicle_id}) has been added to the fleet!")


def update_vehicle_rate(vehicles):
    """
    Finds a vehicle by ID and updates its
    price per minute.
    """
    print_blue("\n--- UPDATE VEHICLE RATE ---")
    view_all_vehicles(vehicles)
    if not vehicles:
        return

    vehicle_id = validate_int("Enter Vehicle ID to update rate (or 0 to cancel) > ", 0)
    if vehicle_id == 0:
        return

    vehicle = find_vehicle_by_id(vehicles, vehicle_id)
    if vehicle is None:
        print_red("  [ERROR] Vehicle not found.")
        return

    print(f"Current rate for {vehicle.model}: ${vehicle.rate_per_min:.2f}/min")
    new_rate = validate_float("Enter new rate per minute ($0.05 - $10.00) > ", 0.05, 10.0)
    vehicle.rate_per_min = new_rate
    print_green(f"  [SUCCESS] Rate updated to ${new_rate:.2f}/min.")


def toggle_maintenance_or_delete(vehicles):
    """
    Lets the admin switch a vehicle's maintenance status
    or delete it from the fleet.
    """
    print_blue("\n--- MAINTENANCE / DELETE VEHICLE ---")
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
        print_green(f"  [SUCCESS] Status updated! New status: {vehicle.get_status()}")
    elif action == 2:
        confirm = input(f"Are you sure you want to delete {vehicle.model}? (y/n) > ").strip().lower()
        if confirm == "y":
            vehicles.remove(vehicle)
            print_green(f"  [SUCCESS] {vehicle.model} has been deleted.")
        else:
            print("  Deletion cancelled.")


def recharge_vehicles(vehicles):
    """
    Recharges all vehicles or a single selected
    vehicle back to 100% battery.
    """
    print_blue("\n--- RECHARGE VEHICLES ---")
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
        print_green("  [SUCCESS] All vehicles have been recharged to 100%!")
    elif choice == 2:
        view_all_vehicles(vehicles)
        vehicle_id = validate_int("Enter Vehicle ID to recharge > ", 1)
        vehicle = find_vehicle_by_id(vehicles, vehicle_id)
        if vehicle is None:
            print_red("  [ERROR] Vehicle not found.")
            return
        vehicle.battery = 100.0
        print_green(f"  [SUCCESS] {vehicle.model} (ID: {vehicle_id}) is now at 100% battery!")


# Member 7 (Radjabov Mirfayzbek)
def admin_login():
    """
    Checks admin username and password
    before opening the admin panel.
    """
    print_blue("\n--- Admin Login ---")
    username = input("Username (or 'b' to back): ")
    if username == "b" or username == "B":
        return False

    password = input("Password: ")
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print_green("  [SUCCESS] Access granted.")
        return True
    else:
        print_red("  [ERROR] Wrong username or password.")
        return False



def admin_menu(vehicles, users, all_orders):
    """
    Calculates live stats (revenue, orders, fleet)
    and runs the main admin menu loop.
    """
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

        print_blue("\n=================================")
        print_blue("        ADMIN PANEL        ")
        print_blue("=================================")
        print_green(f"Revenue: ${total_revenue:.2f} | Orders: {len(all_orders)} | Users: {len(users)}")
        print_green(f"Fleet: {len(vehicles)} total ({scooters_count} scooters, {cars_count} cars) | Available: {available_count}")
        print_blue("--------------------------------")
        print("[1] View All Vehicles")
        print("[2] Add New Vehicle")
        print("[3] Update Vehicle Rate")
        print("[4] Toggle Maintenance / Delete ")
        print("[5] Recharge Vehicles")
        print("[6] Manage Users ")
        print("[7] Global Orders Report")
        print("[8] Log Out")
        print_blue("--------------------------------")

        choice = validate_int("Choose option > ", 1, 8 )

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
        time.sleep(1)


def manage_users(users):
    """
    Lists all users and lets the admin change
    their balance or reset their password.
    """
    if len(users) == 0:
        print("No registered users yet.")
        return

    print_blue("\n--- REGISTERED USERS ---")
    print("Username | Password | Balance | Completed Rides")
    for user in users:
        print(f"{user.username} | {user.password} | ${user.balance:.2f} | {len(user.orders)}")

    action = validate_int("Options: [1] Adjust/Gift User Balance | [2] Reset User Password | [0] Back > ", 0 , 2)
    if action == 0:
        return

    name = input("Enter target username: ")
    target_user = find_user(users, name)

    if target_user is None:
        print_red("  [!] User not found.")
        return
    if action == 1:
        delta = validate_float(f"Enter amount to add/deduct for '{target_user.username}' (e.g., 25 or -10 )> ")
        if target_user.balance + delta < 0:
            print_red("  [!] Error: Insufficient balance.")
            return

        old_bal = target_user.balance
        target_user.add_balance(delta)
        print_green(f" [SUCCESS] Balance updated : ${old_bal:.2f} -> ${target_user.balance:.2f}")

    elif action == 2:
        new_pass = input(f"Enter new password for '{target_user.username}'(min 4 characters): ")
        if len(new_pass) < 4:
            print_red("  [!] Error: Password too short.")   
            return

        target_user.change_password(new_pass)
        print_green(f"  [SUCCESS] Password for '{target_user.username}' reset.")

def show_global_orders_report(all_orders):
    """
    Prints all completed rides and shows revenue
    for scooters, cars, and the total.
    """
    if len(all_orders) == 0:
        print("No rides have been completed yet.")
        return

    print_blue("\n--- GLOBAL ORDERS REPORT ---")
    print("Order ID | User | Date and Time | Type | Model | Time | Cost")
    scooter_rev = 0.0
    scooter_cnt = 0
    car_rev = 0.0
    car_cnt = 0

    for order in all_orders:
        print(
            f"{order['order_id']} | {order['user']} | {order['timestamp']} "
            f"{order['category']} | {order['model']} | {order['minutes']} min | ${order['cost']:.2f}"
        )
        if order["category"] == "Scooter":
            scooter_rev = scooter_rev + order["cost"]
            scooter_cnt = scooter_cnt + 1
        elif order["category"] == "Car":
            car_rev = car_rev + order["cost"]
            car_cnt = car_cnt + 1

    total_rev = scooter_rev + car_rev
    total_cnt = scooter_cnt + car_cnt

    print_blue("--------------------------------")
    print(f"Scooter Revenue: ${scooter_rev:.2f} {scooter_cnt} rides")
    print(f"Car Revenue: ${car_rev:.2f} {car_cnt} rides")
    print_green(f"Total Revenue: ${total_rev:.2f} {total_cnt} rides")