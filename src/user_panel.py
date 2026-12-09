from datetime import datetime

from classes import (
    Car,
    Scooter,
    User,
    Vehicle,
    find_user,
    find_vehicle_by_id,
    generate_order_id,
    validate_float,
    validate_int,
    print_red,
    print_green,
    print_blue
)
import time

# Member 3 (Yusupov Mamur)
def sign_in(users):
    """
    Logs in an existing user with up to 3 password
    attempts and returns the User object or None.
    """
    print_blue("\n--- SIGN IN ---")
    name = input("Username (or 'b' to go back): ").strip()
    if name.lower() == "b" or name == "":
        return None

    user = find_user(users, name)
    if user is None:
        print_red("  [!] User not found.")
        return None

    # user has 3 attempts to enter the right password
    for attempt in range(3, 0, -1):
        password = input("Password: ")
        if user.check_password(password):
            print(f"\n  Welcome back, {user.username}!")
            print(f"  Your balance: ${user.balance:.2f}")
            return user
        else:
            print_red(f"  [!] Wrong password. Attempts left: {attempt - 1}")

    print_red("  [!] Too many wrong attempts. Returning to main menu.")
    return None


def create_account(users):
    """
    Registers a new user with a unique username
    and password, then adds them to the users list.
    """
    print_blue("\n--- CREATE NEW ACCOUNT ---")

    # step 1 - choose username
    while True:
        username = input("Enter desired username (or 'b' to go back): ").strip()
        if username.lower() == "b":
            return None
        if username == "":
            print_red("  [!] Username cannot be empty.")
            continue
        if username.lower() == "admin" or find_user(users, username) is not None:
            print_red("  [!] This username is already taken. Try another one.")
            continue
        break

    # step 2 - choose password
    while True:
        password = input("Enter password (min 4 characters): ")
        confirm = input("Confirm password: ")
        if len(password) < 4:
            print_red("  [!] Password is too short.")
            continue
        if password != confirm:
            print_red("  [!] Passwords do not match.")
            continue
        break

    new_user = User(username, password)
    users.append(new_user)
    print_green(f"  [SUCCESS] Account '{username}' created! You got ${new_user.balance:.2f} welcome bonus.")
    return new_user


def user_menu(vehicles, current_user, all_orders):
    """
    Runs the main menu for a logged-in user
    until they log out or exit the app.
    """
    while True:
        print_blue("\n" + "=" * 45)
        print_blue(f"        USER DASHBOARD: {current_user.username}")
        print_green(f"      Balance: ${current_user.balance:.2f} | Rides: {len(current_user.orders)}")
        print_blue("=" * 45)
        print("[1] Rent Electric Scooter")
        print("[2] Rent Electric Car")
        print("[3] My Orders")
        print("[4] Top Up Balance")
        print("[5] Change Password")
        print("[6] Log Out")
        print("[0] Exit Application")
        print_blue("-" * 45)

        choice = validate_int("Select an option > ", 0, 6)

        if choice == 1:
            rent_scooter(vehicles, current_user, all_orders)
        elif choice == 2:
            rent_car(vehicles, current_user, all_orders)
        elif choice == 3:
            show_my_orders(current_user)
        elif choice == 4:
            top_up_balance(current_user)
        elif choice == 5:
            change_password(current_user)
        elif choice == 6:
            print_green(f"  Goodbye, {current_user.username}! You have been logged out.")
            return "logout"
        elif choice == 0:
            return "exit"
        time.sleep(1)

def change_password(current_user):
    """
    Checks the user's current password and updates
    it after confirming the new one.
    """
    print_blue("\n--- CHANGE PASSWORD ---")
    old_pass = input("Enter current password (or 'b' to cancel): ")
    if old_pass.lower() == "b":
        return

    if not current_user.check_password(old_pass):
        print_red("  [!] Wrong current password.")
        return

    while True:
        new_pass = input("Enter new password (min 4 characters): ")
        if len(new_pass) < 4:
            print_red("  [!] Password is too short.")
            continue

        confirm = input("Confirm new password: ")
        if confirm != new_pass:
            print_red("  [!] Passwords do not match.")
            continue
        break

    current_user.change_password(new_pass)
    print_green("  [SUCCESS] Your password has been changed.")


# Member 4 (Toirov Asilbek)
def top_up_balance(current_user):
    print(f"Your balance: {current_user.balance:.2f}$")
    amount = validate_float("Enter amount to add ($1.00 - $5000.00) > ", 1.0, 5000.0)
    current_user.add_balance(amount)
    print_green(f"  [SUCCESS] You successfully topped up! Your new balance: {current_user.balance:.2f}$")
    

def show_my_orders(current_user):
    """
    Displays a formatted table of the user's completed rides along with
    totals for ride count, duration, and amount spent.
    """
    if not current_user.orders:
        print("  You have no completed rides yet.")
        return

    print(f"\n{'Order ID':<10} | {'Date & Time':<19} | {'Type':<9} | {'Model':<18} | {'Time':<8} | {'Cost':<8}")
    print("-" * 82)

    total_minutes = 0
    total_spent = 0.0

    for order in current_user.orders:
        print(
            f"{order['order_id']:<10} | "
            f"{order['timestamp']:<19} | "
            f"{order['category']:<9} | "
            f"{order['model']:<18} | "
            f"{order['minutes']:<4} min | "
            f"${order['cost']:<7.2f}"
        )
        total_minutes += order["minutes"]
        total_spent += order["cost"]

    print("-" * 82)
    print_green(f"Total Rides: {len(current_user.orders)} | Total Ride Time: {total_minutes} min | Total Spent: ${total_spent:.2f}")


def show_scooters_catalog(vehicles):
    print_blue("\n--- ELECTRIC SCOOTERS (Unlock Fee: $1.00 | Battery Drain: 1.5%/min) ---")
    print(f"{'ID':<6} | {'Model':<24} | {'Battery':<8} | {'Rate/Min':<10} | {'Max Speed':<11} | {'Status':<12}")
    print("-" * 78)

    for v in vehicles:
        if isinstance(v, Scooter):
            print(
                f"{v.vehicle_id:<6} | "
                f"{v.model:<24} | "
                f"{(str(v.battery) + '%'):<8} | "
                f"${v.rate_per_min:<9} | "
                f"{f'{v.max_speed} km/h':<11} | "
                f"{v.get_status():<12}"
            )


def show_cars_catalog(vehicles):
    print_blue("\n--- ELECTRIC CARS (Insurance: $2.00 | 15% OFF for 30+ min | Drain: 0.8%/min) ---")
    print(f"{'ID':<8} | {'Model':<24} | {'Battery':<8} | {'Rate/Min':<9} | {'Seats':<3} | {'Status':<12}")
    print("-" * 73)

    for v in vehicles:
        if isinstance(v, Car):
            print(
                f"{v.vehicle_id:<8} | "
                f"{v.model:<24} | "
                f"{(str(v.battery) + '%'):<8} | "
                f"${v.rate_per_min:<9} | "
                f"{v.seats:<3} | "
                f"{v.get_status():<12}"
            )


def print_receipt(order, battery_used, remaining_battery, updated_balance):
    print_blue("\n" + "=" * 50)
    print_blue("              RIDE SUMMARY & RECEIPT              ")
    print_blue("=" * 50)
    print(f"Order ID        : {order['order_id']}")
    print(f"Date & Time     : {order['timestamp']}")
    print(f"Customer        : {order['user']}")
    print(f"Vehicle         : [{order['category']}] {order['model']} (ID: {order['vehicle_id']})")
    print(f"Duration        : {order['minutes']} min")
    print(f"Pricing Formula : {order['formula']}")
    print(f"Total Paid      : ${order['cost']:.2f}")
    print(f"Battery Used    : -{battery_used:.1f}% (Remaining charge: {remaining_battery:.1f}%)")
    print(f"Updated Balance : ${updated_balance:.2f}")
    print_blue("=" * 50 + "\n")


# Member 1 (Surayegin Aleksandr)
def rent_scooter(vehicles, current_user, all_orders):
    show_scooters_catalog(vehicles)
    process_rental(vehicles, current_user, all_orders, Scooter)


def rent_car(vehicles, current_user, all_orders):
    show_cars_catalog(vehicles)
    process_rental(vehicles, current_user, all_orders, Car)


def process_rental(vehicles: list[Vehicle], current_user: User, all_orders: list, vehicle_class: Scooter | Car):
    """
    Handles the complete rental workflow for a Scooter or Car: validates
    vehicle existence, availability, battery, duration, and user balance,
    then processes payment, drains battery, records the order, and prints a receipt.
    """
    vehicle_type = "Scooter" if vehicle_class is Scooter else "Car"
    vehicle_id = validate_int(f"Enter {vehicle_type} ID to rent (or 0 to go back) > ", 0)
    if vehicle_id == 0: return

    vehicle: Vehicle = find_vehicle_by_id(vehicles, vehicle_id)

    # Check 1: the vehicle exists and belongs to the requested category
    if vehicle is None or not isinstance(vehicle, vehicle_class):
        print_red(f'  [ERROR] {vehicle_type} with this ID does not exist!')
        return

     # Check 2: the vehicle is not under maintenance
    elif not vehicle.is_available:
        print_red('  [ERROR] This vehicle is under MAINTENANCE!')
        return

    # Check 3: the battery is above the minimum level required to start a ride
    elif vehicle.battery < Vehicle.MIN_BATTERY_FOR_RIDE:
        print_red(f"  [ERROR] This vehicle does not have enough battery for ride!")
        return
    
    print_green(f"\n  Selected: {vehicle}")

    # Check 4: ride duration cannot exceed what the battery allows.
    max_min = vehicle.max_possible_minutes()
    minutes = validate_int(f"Enter ride duration in minutes (1 - {max_min}, or 0 to cancel) > ", 0, max_min)

    if minutes == 0: return
    
    cost = vehicle.calculate_cost(minutes) 
    formula = vehicle.get_pricing_formula(minutes)

     # Check 5: the user has enough money
    if current_user.balance < cost:
        print_red(f"  [ERROR] You dont have enough money! You're short by {(cost - current_user.balance):.2f}$")
        return

    print(f"Estimated cost: {cost:.2f}$")
    confirm = input("Confirm ride and payment? (y/n)> ").lower()
    if confirm != 'y': return

    current_user.deduct_balance(cost)
    battery_used = vehicle.consume_battery(minutes)
    order_id = generate_order_id(all_orders)

    order = {
        "order_id": order_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "user": current_user.username,
        "category": vehicle_type,
        "model": vehicle.model,
        "vehicle_id": vehicle.vehicle_id,
        "minutes": minutes,
        "formula": formula,
        "cost": cost
    }

    current_user.add_order(order)
    all_orders.append(order)
    print_receipt(order, battery_used, vehicle.battery, current_user.balance)