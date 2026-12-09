from admin_panel import admin_login, admin_menu
from classes import Car, Scooter, validate_int, print_blue, print_green
from user_panel import create_account, sign_in, user_menu
import time

# Member 2 (Abbosov Izzat)
def print_welcome_banner():
    print_blue("=" * 41)
    print_blue("   WELCOME TO CITY RIDE SHARING SYSTEM   ")
    print_blue("=" * 41)
    print_blue("          Your ride. Your city.          ")
    print()
    print_green("Admin Auth: 'admin' (pass: admin123)")


def print_auth_menu():
    print("[1] Sign In (User Account)")
    print("[2] Create Account (New User - Get $5.00 Welcome Bonus!)")
    print("[3] Admin Panel Login (System Administrator)")
    print("[0] Exit Application")


def main():
    """
    Sets up the starting fleet, users, and orders,
    then runs the main menu loop.
    """
    users = []
    all_orders = []
    vehicles = [
        Scooter(101, "Xiaomi Mi Pro 2", 0.15, 85, 25) ,
        Scooter(102, "Ninebot KickScooter Max", 0.18, 92, 30),
        Scooter(103, "Dualtron Mini Special", 0.25, 12, 40),
        Scooter(104, "Segway Air T15", 0.14, 65, 20),
        Car(201, "Chevrolet Spark EV", 0.40, 78, 4),
        Car(202, "BYD Dolphin", 0.55, 95, 5),
        Car(203, "Tesla Model 3 Long Range", 0.85, 100, 5),
        Car(204, "Nissan Leaf", 0.45, 10, 5)
        ]
    print_welcome_banner()

    while True:
        print_auth_menu()
        choice = validate_int("Select an option > ", 0, 3)
        if choice == 1:
            current_user = sign_in(users)
            if current_user is not None:
                action = user_menu(vehicles, current_user, all_orders)

                if action == "exit":
                    print_green("Thank you for using City Ride Sharing!")
                    break

        elif choice == 2:
            create_account(users)
            time.sleep(1)

        elif choice == 3:
            if admin_login():
                admin_menu(vehicles, users, all_orders)

        elif choice == 0:
            print_green("Thank you for using City Ride Sharing!")
            break

main()