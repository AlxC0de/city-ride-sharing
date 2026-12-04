# City Ride Sharing

**Your ride. Your city.**

## Project Overview

City Ride Sharing is a console-based Python application designed to simulate an electric scooter and car rental system.

The project aims to provide a convenient vehicle rental experience, including rental cost calculation, battery monitoring, balance management, and fleet administration.

The application demonstrates fundamental Python programming and Object-Oriented Programming (OOP) concepts.

## Features

### User Features

- User registration and authentication
- $5.00 welcome bonus for new users
- Electric scooter and car rental
- Vehicle catalogs with pricing and availability
- Account balance management and simulated top-ups ($1.00–$5,000.00)
- Rental history
- Detailed rental receipts
- Password management

### Administrator Features

- Administrator authentication
- View all vehicles in the fleet
- Add new scooters and cars
- Update vehicle rental rates
- Manage vehicle maintenance status
- Delete vehicles from the system
- Recharge vehicle batteries
- View registered users, adjust balances, and reset passwords
- View global orders and revenue reports by vehicle category
- Dashboard with fleet availability, user count, order count, and total revenue

## Project Structure

| File | Description |
| --- | --- |
| `main.py` | Application entry point and main menu |
| `classes.py` | OOP classes, input validation, and helper functions |
| `user_panel.py` | User accounts, vehicle rentals, balance, and order history |
| `admin_panel.py` | Administrator panel and fleet management |
| `README.md` | Project documentation |
| `.gitignore` | Excludes unnecessary local files from Git |
| `LICENSE` | Project license |

## Requirements

- Python 3.10 or higher
- Git (for cloning the repository)
- No external Python libraries required

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/AlxC0de/city-ride-sharing.git
```

### 2. Navigate to the project directory

```bash
cd city-ride-sharing
```

### 3. Run the application

```bash
python main.py
```

### Administrator Access

To access the administrator panel, select option 3 from the main menu.

Default demonstration credentials:

- Username: `admin`
- Password: `admin123`

These credentials are intended for educational demonstration only.

## Pricing System

| Parameter | Electric Scooter | Electric Car |
| --- | --- | --- |
| Fixed fee | $1.00 unlock fee | $2.00 insurance fee |
| Rental rate | Per minute | Per minute |
| Battery consumption | 1.5% per minute | 0.8% per minute |
| Minimum starting battery | 15% | 15% |
| Long-ride discount | None | 15% for 30+ minutes |

### Scooter Rental Formula

```text
Total Cost = Unlock Fee + (Duration × Rate per Minute)
```

### Car Rental Formula

```text
Total Cost = Insurance Fee + (Duration × Rate per Minute)
```

For car rentals lasting 30 minutes or more, a 15% discount is applied to the total cost.

```text
Discounted Cost = Total Cost × 0.85
```

### Rental Workflow

1. Sign in and select a vehicle category.
2. Choose a vehicle by its ID.
3. Enter a rental duration within the available battery capacity.
4. Review the calculated cost and confirm the rental.
5. The system deducts the cost from the user balance, updates the battery level, records the order, and displays a receipt.

The system rejects unavailable vehicles, vehicles with less than 15% battery, and rentals with insufficient account balance. Battery consumption is measured in percentage points per minute.

### Initial Fleet

The application starts with four scooters and four cars. Administrators can modify the fleet and rental rates during the session.

| ID | Model | Rate per Minute | Initial Battery |
| --- | --- | --- | --- |
| 101 | Xiaomi Mi Pro 2 | $0.15 | 85% |
| 102 | Ninebot KickScooter Max | $0.18 | 92% |
| 103 | Dualtron Mini Special | $0.25 | 12% |
| 104 | Segway Air T15 | $0.14 | 65% |
| 201 | Chevrolet Spark EV | $0.40 | 78% |
| 202 | BYD Dolphin | $0.55 | 95% |
| 203 | Tesla Model 3 Long Range | $0.85 | 100% |
| 204 | Nissan Leaf | $0.45 | 10% |

## Programming Concepts

The project demonstrates the following Python programming concepts:

- Variables and data types
- Conditional statements
- Loops
- Lists and dictionaries
- Functions and modules
- Exception handling
- Input validation
- Object-Oriented Programming (OOP)

### Object-Oriented Programming

| Class | Description |
| --- | --- |
| `Vehicle` | Base class containing common vehicle properties and methods |
| `Scooter` | Inherits from Vehicle and implements scooter-specific pricing |
| `Car` | Inherits from Vehicle and implements car-specific pricing and discounts |
| `User` | Manages user information, balance, passwords, and rental orders |

### Class Hierarchy

```text
Vehicle
├── Scooter
└── Car

User
```

### OOP Principles

- **Inheritance:** Scooter and Car inherit from the Vehicle class.
- **Polymorphism:** Each vehicle type implements its own rental cost calculation.
- **Abstraction:** Common vehicle properties and methods are defined in the Vehicle class.
- **Method Overriding:** Child classes redefine methods such as `calculate_cost()` and `get_pricing_formula()`.

## Data Storage

The application stores data in Python lists during runtime.

| Variable | Description |
| --- | --- |
| `vehicles` | Stores all scooters and cars |
| `users` | Stores registered user accounts |
| `all_orders` | Stores rental orders |

Rental orders are represented using dictionaries containing information about the customer, vehicle, rental duration, pricing, and total cost.

Data is not permanently saved after the application is closed.

## Console Examples

### Main Menu

```text
=========================================
   WELCOME TO CITY RIDE SHARING SYSTEM
=========================================
          Your ride. Your city.

[1] Sign In (User Account)
[2] Create Account (New User - Get $5.00 Welcome Bonus!)
[3] Admin Panel Login (System Administrator)
[0] Exit Application
```

### User Dashboard

Simplified example:

```text
[1] Rent Electric Scooter
[2] Rent Electric Car
[3] My Orders
[4] Top Up Balance
[5] Change Password
[6] Log Out
[0] Exit Application
```

### Administrator Menu

Simplified example:

```text
===============================
          ADMIN PANEL
===============================

[1] View All Vehicles
[2] Add New Vehicle
[3] Update Vehicle Rate
[4] Toggle Maintenance / Delete
[5] Recharge Vehicles
[6] Manage Users
[7] Global Orders Report
[8] Log Out
```

## Git and Version Control

The project uses Git and GitHub for team collaboration and version control.

Team members work in separate branches and submit their changes through pull requests.

The `.gitignore` file prevents unnecessary local files from being included in the repository:

- `__pycache__/` — Python cache directories
- `*.pyc` — Compiled Python files
- `.vscode/` — Local Visual Studio Code settings
- `.idea/` — Local JetBrains IDE settings

## Development Status

The core user and administrator features are implemented in the current version. The application supports the complete simulated rental workflow, from account creation to order reporting.

The project is intended for educational demonstration, not production use. Data is stored only for the current session, passwords are stored in plain text, and administrator credentials are fixed demonstration values. Further validation and automated testing are recommended.

The application is an educational simulation and does not use a database, real payment processing, or production-level authentication.

## Future Improvements

Possible future improvements include:

- Database integration for permanent data storage
- Secure password hashing
- Graphical User Interface (GUI)
- Improved authentication and security
- Automated testing and stronger numeric input validation
- Enhanced financial reports

## Team Members

| Member | Full Name | Student ID | Contribution |
| --- | --- | --- | --- |
| Member 1 | Surayegin Aleksandr | B0610017 | Team leadership, OOP classes, and rental logic |
| Member 2 | Abbosov Izzat | B0610012 | Main menu, input validation, and helper functions |
| Member 3 | Yusupov Mamur | B0610009 | User authentication and account management |
| Member 4 | Toirov Asilbek | B0610020 | Balance management, catalogs, order history, and receipts |
| Member 5 | Abidjanov Muhammad Ali | B0610059 | Vehicle fleet management |
| Member 6 | O'lmasov Mirjalol | B0610050 | README documentation, .gitignore, and presentation |
| Member 7 | Radjabov Mirfayzbek | B0610066 | Administrator authentication, user management, and reports |

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
