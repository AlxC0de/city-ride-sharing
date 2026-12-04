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
)

# Member 3
def sign_in(users):
    pass


def create_account(users):
    pass


def user_menu(vehicles, current_user, all_orders):
    pass


def change_password(current_user):
    pass


# Member 4
def top_up_balance(current_user):
    print(f"Your balance: {current_user.balance:.2f}$")
    amount = validate_float("Enter amount to add ($1.00 - $5000.00) > ", 1.0, 5000.0)
    current_user.add_balance(amount)
    print(f"  [SUCCESS] You successfully topped up! Your new balance: {current_user.balance:.2f}$")
    



def show_my_orders(current_user):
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
    print(f"Total Rides: {len(current_user.orders)} | Total Ride Time: {total_minutes} min | Total Spent: ${total_spent:.2f}")


def show_scooters_catalog(vehicles):
    print("\n--- ELECTRIC SCOOTERS (Unlock Fee: $1.00 | Battery Drain: 1.5%/min) ---")
    print(f"{'ID':<8} | {'Model':<18} | {'Battery':<8} | {'Rate/Min':<9} | {'Max Speed':<11} | {'Status':<12}")
    print("-" * 78)

    for v in vehicles:
        if isinstance(v, Scooter):
            print(
                f"{v.vehicle_id:<8} | "
                f"{v.model:<18} | "
                f"{v.battery:<7.1f}% | "
                f"${v.rate_per_min:<8.2f} | "
                f"{f'{v.max_speed} km/h':<11} | "
                f"{v.get_status():<12}"
            )


def show_cars_catalog(vehicles):
    print("\n--- ELECTRIC CARS (Insurance: $2.00 | 15% OFF for 30+ min | Drain: 0.8%/min) ---")
    print(f"{'ID':<8} | {'Model':<18} | {'Battery':<8} | {'Rate/Min':<9} | {'Seats':<6} | {'Status':<12}")
    print("-" * 73)

    for v in vehicles:
        if isinstance(v, Car):
            print(
                f"{v.vehicle_id:<8} | "
                f"{v.model:<18} | "
                f"{v.battery:<7.1f}% | "
                f"${v.rate_per_min:<8.2f} | "
                f"{v.seats:<6} | "
                f"{v.get_status():<12}"
            )


def print_receipt(order, battery_used, remaining_battery, updated_balance):
    print("\n" + "=" * 50)
    print("              RIDE SUMMARY & RECEIPT              ")
    print("=" * 50)
    print(f"Order ID        : {order['order_id']}")
    print(f"Date & Time     : {order['timestamp']}")
    print(f"Customer        : {order['user']}")
    print(f"Vehicle         : [{order['category']}] {order['model']} (ID: {order['vehicle_id']})")
    print(f"Duration        : {order['minutes']} min")
    print(f"Pricing Formula : {order['formula']}")
    print(f"Total Paid      : ${order['cost']:.2f}")
    print(f"Battery Used    : -{battery_used:.1f}% (Remaining charge: {remaining_battery:.1f}%)")
    print(f"Updated Balance : ${updated_balance:.2f}")
    print("=" * 50 + "\n")


# Member 1
def rent_scooter(vehicles, current_user, all_orders):
    show_scooters_catalog(vehicles)
    process_rental(vehicles, current_user, all_orders, Scooter)


def rent_car(vehicles, current_user, all_orders):
    show_cars_catalog(vehicles)
    process_rental(vehicles, current_user, all_orders, Car)


def process_rental(vehicles: list[Vehicle], current_user: User, all_orders: list, vehicle_class: Scooter | Car):
    vehicle_type = "Scooter" if vehicle_class is Scooter else "Car"
    vehicle_id = validate_int(f"Enter {vehicle_type} ID to rent (or 0 to go back) > ", 0)
    if vehicle_id == 0: return

    vehicle: Vehicle = find_vehicle_by_id(vehicles, vehicle_id)

    # Check 1: the vehicle exists and belongs to the requested category
    if vehicle is None or not isinstance(vehicle, vehicle_class):
        print(f'  [ERROR] {vehicle_type} with this ID does not exist!')
        return

     # Check 2: the vehicle is not under maintenance
    elif not vehicle.is_available:
        print('  [ERROR] This vehicle is under MAINTENANCE!')
        return

    # Check 3: the battery is above the minimum level required to start a ride
    elif vehicle.battery < Vehicle.MIN_BATTERY_FOR_RIDE:
        print(f"  [ERROR] This vehicle does not have enough battery for ride!")
        return
    
    print(f"\n  Selected: {vehicle}")

    # Check 4: ride duration cannot exceed what the battery allows.
    max_min = vehicle.max_possible_minutes()
    minutes = validate_int(f"Enter ride duration in minutes (1 - {max_min}, or 0 to cancel) > ", 0, max_min)

    if minutes == 0: return
    
    cost = vehicle.calculate_cost(minutes) 
    formula = vehicle.get_pricing_formula(minutes)

     # Check 5: the user has enough money
    if current_user.balance < cost:
        print(f"  [ERROR] You dont have enough money! You're short by {(cost - current_user.balance):.2f}$")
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




