# Hotel Reservation System CLI

Welcome to the **Hotel Reservation System**, a lightweight Command Line Interface (CLI) application for managing hotel rooms, customers, and bookings. This project was developed as a comprehensive Python milestone to demonstrate file handling, Pandas data manipulation, and software architecture.

## Overview
The Hotel Reservation System acts as a digital front desk. It operates entirely without a traditional database (SQL/NoSQL) by using **CSV files** (`data/rooms.csv`, `data/customers.csv`, `data/bookings.csv`) to store all persistent records. The Pandas library is used to swiftly read, filter, validate, and write back data.

## Features
* **Room Management**: Search for available rooms across specific date ranges and filter by room type.
* **Customer Management**: Register new customers with email validation and unique ID generation.
* **Booking Management**: Create new bookings and calculate total costs dynamically based on the nightly room rate. Cancel existing bookings without deleting their records.
* **Reports & Analytics**: Generate real-time reports including booking summaries, revenue analysis, room occupancy rates, and top customer statistics.

## Project Structure
```text
Hotel/
├── main.py                     # Entry point containing the interactive CLI menu loop
├── utils.py                    # Shared utilities for loading/saving CSVs, date validation, and ID generation
├── reports.py                  # Analytics engine generating real-time metrics
├── managers/                   # Core business logic modules
│   ├── room_manager.py         # Handles room availability and filtering logic
│   ├── customer_manager.py     # Handles customer registration and validation
│   └── booking_manager.py      # Orchestrates bookings, checking constraints, and cost calculation
└── data/                       # Directory generated automatically for CSV storage
    ├── rooms.csv               
    ├── customers.csv           
    └── bookings.csv            
```

## Requirements
* Python 3.7+
* Pandas library (`pandas`)

## Installation & Setup
1. **Clone or Download** the repository to your local machine.
2. **Install Dependencies**: Open your terminal or command prompt in the project folder and run:
   ```bash
   pip install -r requirements.txt
   ```
   *(If `requirements.txt` is missing, you can simply run `pip install pandas`)*
3. **Run the Application**:
   ```bash
   python main.py
   ```

## Usage
Upon running `python main.py`, you will be greeted by an interactive menu:

```text
==================================================
          HOTEL RESERVATION SYSTEM MENU           
==================================================
1. View All Rooms
2. Search Available Rooms
3. View All Customers
4. Add New Customer
5. View All Bookings
6. Create New Booking
7. Cancel a Booking
8. Reports & Analytics
9. Exit
==================================================
```
Simply type the number of the action you wish to perform and press Enter. Follow the prompts for any required inputs (e.g., Dates in `YYYY-MM-DD` format).

## Future Improvements
* **Database Integration**: Migrate from CSV files to a SQLite or PostgreSQL database for safer concurrent access.
* **Graphical User Interface (GUI)**: Implement a web frontend (e.g., using Flask or Django) to replace the CLI.
* **Advanced Error Logging**: Integrate the Python `logging` module to track system crashes or incorrect data formats without stopping execution.
