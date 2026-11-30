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
    pass


def add_new_vehicle(vehicles):
    pass


def update_vehicle_rate(vehicles):
    pass


def toggle_maintenance_or_delete(vehicles):
    pass


def recharge_vehicles(vehicles):
    pass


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