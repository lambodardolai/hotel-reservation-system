import pandas as pd
from utils import load_csv, save_csv, validate_date, generate_id
from managers.room_manager import load_rooms, find_available_rooms
from managers.customer_manager import load_customers

# Define the columns that represent a booking in our bookings.csv file
BOOKINGS_COLUMNS = ['booking_id', 'customer_id', 'room_id', 'check_in_date', 'check_out_date', 'total_price', 'status']

def load_bookings():
    """
    Safely load the bookings DataFrame from data/bookings.csv.
    """
    return load_csv('bookings.csv', BOOKINGS_COLUMNS)

def get_all_bookings():
    """
    Retrieve all booking records as a DataFrame.
    """
    return load_bookings()

def create_booking(customer_id, room_id, check_in_str, check_out_str):
    """
    Creates a new reservation if all validations pass.
    
    Parameters:
        customer_id (str): ID of the customer booking the room (e.g. 'C1')
        room_id (str): ID of the room being booked (e.g. 'R101')
        check_in_str (str): Desired check-in date in 'YYYY-MM-DD'
        check_out_str (str): Desired check-out date in 'YYYY-MM-DD'
        
    Returns:
        booking_id (str): The auto-generated ID of the new booking (e.g. 'B2')
        
    Raises:
        ValueError: If dates are invalid, customer/room doesn't exist, or room is occupied.
    """
    # Remove any extra spaces from the IDs
    customer_id = customer_id.strip()
    room_id = room_id.strip()
    
    # -------------------------------------------------------------
    # 1. Validate Customer Existence
    # -------------------------------------------------------------
    customers_df = load_customers()
    
    # Check if the customer ID exists directly using Pandas
    if customer_id not in customers_df['customer_id'].astype(str).str.strip().values:
        raise ValueError(f"Customer with ID '{customer_id}' does not exist.")
        
    # -------------------------------------------------------------
    # 2. Validate Room Existence
    # -------------------------------------------------------------
    rooms_df = load_rooms()
    
    # Check if the room ID exists directly using Pandas
    if room_id not in rooms_df['room_id'].astype(str).str.strip().values:
        raise ValueError(f"Room with ID '{room_id}' does not exist.")
        
    # -------------------------------------------------------------
    # 3. Validate Date Logic
    # -------------------------------------------------------------
    check_in = validate_date(check_in_str)
    check_out = validate_date(check_out_str)
    
    if check_out <= check_in:
        raise ValueError("Check-out date must be after check-in date.")
        
    # -------------------------------------------------------------
    # 4. Check Room Availability (Prevention of Double-Booking)
    # -------------------------------------------------------------
    available_rooms = find_available_rooms(check_in, check_out)
    
    # Check if the requested room ID is in the available rooms dataframe
    if room_id not in available_rooms['room_id'].astype(str).str.strip().values:
        raise ValueError(f"Room '{room_id}' is not available between {check_in} and {check_out}.")
        
    # -------------------------------------------------------------
    # 5. Calculate Total Price (nights * room nightly rate)
    # -------------------------------------------------------------
    # Calculate number of nights using dates subtraction
    time_difference = check_out - check_in
    nights = time_difference.days
    
    # Extract the nightly price using Pandas filtering
    matching_room = rooms_df[rooms_df['room_id'].astype(str).str.strip() == room_id]
    room_price = float(matching_room['price_per_night'].iloc[0])
            
    total_price = nights * room_price
    
    # -------------------------------------------------------------
    # 6. Save Booking
    # -------------------------------------------------------------
    bookings_df = load_bookings()
    # Generate the next unique booking ID
    booking_id = generate_id('B', bookings_df, 'booking_id')
    
    # Create the new booking record row
    new_record = pd.DataFrame([{
        'booking_id': booking_id,
        'customer_id': customer_id,
        'room_id': room_id,
        'check_in_date': check_in.strftime('%Y-%m-%d'),
        'check_out_date': check_out.strftime('%Y-%m-%d'),
        'total_price': total_price,
        'status': 'Confirmed'
    }])
    
    # Append the new record to the list of bookings and save it to bookings.csv
    bookings_df = pd.concat([bookings_df, new_record], ignore_index=True)
    save_csv(bookings_df, 'bookings.csv')
    
    return booking_id

def cancel_booking(booking_id):
    """
    Cancels an existing booking by changing its status to 'Cancelled'.
    
    Parameters:
        booking_id (str): ID of the booking to cancel (e.g. 'B1')
        
    Raises:
        ValueError: If booking is not found or is already cancelled.
    """
    booking_id = booking_id.strip()
    bookings_df = load_bookings()
    
    if bookings_df.empty:
        raise ValueError("No bookings found in the system.")
        
    # Find the matching booking using Pandas filtering
    mask = bookings_df['booking_id'].astype(str).str.strip() == booking_id
    
    # If the booking ID was not found, raise an error
    if not mask.any():
        raise ValueError(f"Booking ID '{booking_id}' not found.")
        
    # Check if the booking is already cancelled
    if bookings_df.loc[mask, 'status'].iloc[0] == 'Cancelled':
        raise ValueError(f"Booking ID '{booking_id}' is already cancelled.")
        
    # Set status to Cancelled and save
    bookings_df.loc[mask, 'status'] = 'Cancelled'
    save_csv(bookings_df, 'bookings.csv')
