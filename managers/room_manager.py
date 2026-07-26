import pandas as pd
from utils import load_csv, validate_date

# Define headers for rooms and bookings CSV databases
ROOMS_COLUMNS = ['room_id', 'room_type', 'price_per_night', 'max_occupancy']
BOOKINGS_COLUMNS = ['booking_id', 'customer_id', 'room_id', 'check_in_date', 'check_out_date', 'total_price', 'status']

def load_rooms():
    """
    Safely load the rooms DataFrame from data/rooms.csv.
    """
    return load_csv('rooms.csv', ROOMS_COLUMNS)

def load_bookings():
    """
    Safely load the bookings DataFrame from data/bookings.csv.
    """
    return load_csv('bookings.csv', BOOKINGS_COLUMNS)

def get_all_rooms():
    """
    Retrieve all rooms in the hotel database.
    """
    return load_rooms()

def find_available_rooms(check_in_date, check_out_date, room_type=None):
    """
    Finds and returns all rooms that are not booked during the selected date range.
    
    Parameters:
        check_in_date (date or str): Desired start of stay
        check_out_date (date or str): Desired end of stay
        room_type (str, optional): Filters for 'Single', 'Double', or 'Suite'
        
    Returns:
        available_rooms (DataFrame): A subset of rooms that are free
        
    Raises:
        ValueError: If check-out is on or before check-in.
    """
    # If the inputs are raw text strings, validate and convert them to date objects
    if isinstance(check_in_date, str):
        check_in_date = validate_date(check_in_date)
    if isinstance(check_out_date, str):
        check_out_date = validate_date(check_out_date)
        
    # Ensure dates are logical
    if check_out_date <= check_in_date:
        raise ValueError("Check-out date must be after check-in date.")
        
    rooms_df = load_rooms()
    bookings_df = load_bookings()
    
    # -------------------------------------------------------------
    # 1. Identify which bookings overlap with our requested dates
    # -------------------------------------------------------------
    booked_room_ids = set()
    
    for index, booking in bookings_df.iterrows():
        # Only check active bookings (ignore cancelled ones)
        if str(booking['status']).strip() == 'Confirmed':
            try:
                # Convert booking's stored check-in and check-out to date objects
                existing_in = validate_date(str(booking['check_in_date']))
                existing_out = validate_date(str(booking['check_out_date']))
            except ValueError:
                # If date format is corrupt in the database, skip this record
                continue
                
            # Check for overlap:
            # A booking overlaps if it starts before our check-out AND ends after our check-in
            if existing_in < check_out_date and existing_out > check_in_date:
                booked_room_ids.add(str(booking['room_id']).strip())
                
    # -------------------------------------------------------------
    # 2. Filter out the booked rooms from the main rooms list
    # -------------------------------------------------------------
    available_indices = []
    
    for index, row in rooms_df.iterrows():
        room_id_str = str(row['room_id']).strip()
        # If the room ID is not in our set of blocked room IDs, it is available
        if room_id_str not in booked_room_ids:
            available_indices.append(index)
            
    # Select only the available room rows
    available_rooms = rooms_df.loc[available_indices]
    
    # -------------------------------------------------------------
    # 3. Filter by room type if requested
    # -------------------------------------------------------------
    if room_type:
        type_indices = []
        for index, row in available_rooms.iterrows():
            current_type = str(row['room_type']).strip().lower()
            target_type = room_type.strip().lower()
            if current_type == target_type:
                type_indices.append(index)
        # Select only the rooms matching the requested type
        available_rooms = available_rooms.loc[type_indices]
        
    return available_rooms
