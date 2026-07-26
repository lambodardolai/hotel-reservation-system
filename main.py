import sys
import os
import pandas as pd

# Add the folder containing main.py to Python's system search path.
# This ensures that Python can find and import our 'utils' and 'managers' modules,
# regardless of where we run the script from.
current_folder = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_folder)

# Import the validated functions from our managers and utils
from utils import validate_date
from managers.room_manager import get_all_rooms, find_available_rooms
from managers.customer_manager import get_all_customers, add_customer
from managers.booking_manager import get_all_bookings, create_booking, cancel_booking
from reports import (
    generate_booking_summary,
    generate_revenue_report,
    generate_room_occupancy_report,
    generate_customer_statistics
)

def print_header(title):
    """
    Format and print a consistent header banner for CLI screens.
    """
    print("\n" + "=" * 50)
    # Centers the title text inside a block of '=' characters
    print(f" {title.upper()} ".center(50, "="))
    print("=" * 50)

def print_dataframe(df, empty_message="No records found."):
    """
    Neatly print a Pandas DataFrame as a table without indices,
    replacing column underscores with spaces for readability.
    """
    # If there is no data in the table, print a friendly message and stop
    if df.empty:
        print(f"\n{empty_message}")
        return
        
    # Create a copy of the table to avoid modifying the original data
    display_df = df.copy()
    
    # Format column names to look nice: e.g. price_per_night -> Price Per Night
    new_column_names = []
    for col in display_df.columns:
        # Replace underscores with spaces
        clean_col = col.replace('_', ' ')
        # Capitalize the first letter of each word
        title_col = clean_col.title()
        new_column_names.append(title_col)
        
    # Reassign the formatted names back to the DataFrame columns
    display_df.columns = new_column_names
    
    # Print the table representation without the row index numbers (0, 1, 2...)
    print("\n" + display_df.to_string(index=False))

def cli_view_rooms():
    """
    CLI Option 1: Displays a list of all hotel rooms.
    """
    print_header("View All Rooms")
    rooms = get_all_rooms()
    print_dataframe(rooms)

def cli_search_rooms():
    """
    CLI Option 2: Search for available rooms by check-in/check-out dates and room type.
    """
    print_header("Search Available Rooms")
    try:
        check_in = input("Enter Check-in Date (YYYY-MM-DD): ").strip()
        check_out = input("Enter Check-out Date (YYYY-MM-DD): ").strip()
        
        # Validate that the entered dates are in YYYY-MM-DD format before search
        validate_date(check_in)
        validate_date(check_out)
        
        room_type = input("Enter Room Type (Single/Double/Suite, press Enter for all): ").strip()
        # If the user pressed enter without typing anything, search for all room types
        if not room_type:
            room_type = None
            
        # Retrieve rooms that are available during these dates
        available_rooms_df = find_available_rooms(check_in, check_out, room_type)
        
        # Build a message if no rooms match the criteria
        if room_type:
            no_match_msg = f"No rooms available of type '{room_type}' for dates {check_in} to {check_out}."
        else:
            no_match_msg = f"No rooms available for dates {check_in} to {check_out}."
            
        print_dataframe(available_rooms_df, no_match_msg)
        
    except ValueError as e:
        # If validation fails, display a clean error message
        print(f"\n[Error] {e}")

def cli_view_customers():
    """
    CLI Option 3: Displays all registered customers.
    """
    print_header("View All Customers")
    customers = get_all_customers()
    print_dataframe(customers)

def cli_add_customer():
    """
    CLI Option 4: Registers a new customer after capturing name, email, and phone.
    """
    print_header("Add New Customer")
    try:
        name = input("Enter Customer Name: ").strip()
        email = input("Enter Email Address: ").strip()
        phone = input("Enter Phone Number: ").strip()
        
        # Register customer and get the generated ID
        customer_id = add_customer(name, email, phone)
        print(f"\n[Success] Customer registered successfully with ID: {customer_id}")
    except ValueError as e:
        print(f"\n[Error] {e}")

def cli_view_bookings():
    """
    CLI Option 5: Displays all reservations.
    """
    print_header("View All Bookings")
    bookings = get_all_bookings()
    print_dataframe(bookings)

def cli_create_booking():
    """
    CLI Option 6: Places a new reservation after validating dates, customer and room IDs.
    """
    print_header("Create New Booking")
    try:
        customer_id = input("Enter Customer ID (e.g. C1): ").strip()
        room_id = input("Enter Room ID (e.g. R101): ").strip()
        check_in = input("Enter Check-in Date (YYYY-MM-DD): ").strip()
        check_out = input("Enter Check-out Date (YYYY-MM-DD): ").strip()
        
        # Place the booking and get the generated booking ID
        booking_id = create_booking(customer_id, room_id, check_in, check_out)
        print(f"\n[Success] Booking created successfully! Booking ID: {booking_id}")
    except ValueError as e:
        print(f"\n[Error] {e}")

def cli_cancel_booking():
    """
    CLI Option 7: Cancels an existing reservation by booking ID.
    """
    print_header("Cancel a Booking")
    try:
        booking_id = input("Enter Booking ID to cancel: ").strip()
        cancel_booking(booking_id)
        print(f"\n[Success] Booking '{booking_id}' has been cancelled successfully.")
    except ValueError as e:
        print(f"\n[Error] {e}")

def cli_reports_menu():
    """
    CLI Option 8: Displays the Reports & Analytics submenu.
    """
    while True:
        print_header("Reports & Analytics")
        print("1. Booking Summary")
        print("2. Revenue Report")
        print("3. Room Occupancy")
        print("4. Customer Statistics")
        print("5. Back to Main Menu")
        print("=" * 50)
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            print_header("Booking Summary")
            data = generate_booking_summary()
            print(f"Total Bookings:     {data['total']}")
            print(f"Confirmed Bookings: {data['confirmed']}")
            print(f"Cancelled Bookings: {data['cancelled']}")
        elif choice == '2':
            print_header("Revenue Report")
            data = generate_revenue_report()
            print(f"Total Revenue:   ${data['total_revenue']:.2f}")
            print(f"Average Booking: ${data['average_value']:.2f}")
            print(f"Highest Booking: ${data['highest_value']:.2f}")
            print(f"Lowest Booking:  ${data['lowest_value']:.2f}")
        elif choice == '3':
            print_header("Room Occupancy")
            data = generate_room_occupancy_report()
            print(f"Total Rooms:     {data['total_rooms']}")
            print(f"Occupied Rooms:  {data['occupied_rooms']}")
            print(f"Available Rooms: {data['available_rooms']}")
            print(f"Occupancy Rate:  {data['occupancy_rate']:.1f}%")
        elif choice == '4':
            print_header("Customer Statistics")
            data = generate_customer_statistics()
            print(f"Total Customers:          {data['total_customers']}")
            print(f"Top Customer:             {data['top_customer_name']}")
            print(f"Top Customer's Bookings:  {data['top_customer_bookings']}")
        elif choice == '5':
            break
        else:
            print("\n[Invalid Choice] Please select a number between 1 and 5.")
            
        if choice in ['1', '2', '3', '4']:
            input("\nPress Enter to return to the Reports menu...")

def main():
    """
    Core interactive user menu loop.
    """
    while True:
        print_header("Hotel Reservation System Menu")
        print("1. View All Rooms")
        print("2. Search Available Rooms")
        print("3. View All Customers")
        print("4. Add New Customer")
        print("5. View All Bookings")
        print("6. Create New Booking")
        print("7. Cancel a Booking")
        print("8. Reports & Analytics")
        print("9. Exit")
        print("=" * 50)
        
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == '1':
            cli_view_rooms()
        elif choice == '2':
            cli_search_rooms()
        elif choice == '3':
            cli_view_customers()
        elif choice == '4':
            cli_add_customer()
        elif choice == '5':
            cli_view_bookings()
        elif choice == '6':
            cli_create_booking()
        elif choice == '7':
            cli_cancel_booking()
        elif choice == '8':
            cli_reports_menu()
        elif choice == '9':
            print("\nThank you for using the Hotel Reservation System. Goodbye!\n")
            break
        else:
            print("\n[Invalid Choice] Please select a number between 1 and 9.")
            
        input("\nPress Enter to return to the menu...")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        # Catch Ctrl+C interruptions cleanly
        print("\n\nApplication interrupted. Goodbye!")
        sys.exit(0)
