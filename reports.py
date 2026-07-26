import pandas as pd
from datetime import date
from managers.booking_manager import get_all_bookings
from managers.room_manager import get_all_rooms
from managers.customer_manager import get_all_customers

def generate_booking_summary():
    """
    Analyzes bookings to return the total, confirmed, and cancelled counts.
    """
    try:
        bookings = get_all_bookings()
    except Exception:
        # Fallback if file is missing or corrupt
        return {"total": 0, "confirmed": 0, "cancelled": 0}
        
    if bookings.empty:
        return {"total": 0, "confirmed": 0, "cancelled": 0}
        
    total = len(bookings)
    confirmed = len(bookings[bookings['status'].astype(str).str.strip() == 'Confirmed'])
    cancelled = len(bookings[bookings['status'].astype(str).str.strip() == 'Cancelled'])
    
    return {"total": total, "confirmed": confirmed, "cancelled": cancelled}

def generate_revenue_report():
    """
    Calculates revenue statistics from confirmed bookings.
    """
    try:
        bookings = get_all_bookings()
    except Exception:
        return {"total_revenue": 0.0, "average_value": 0.0, "highest_value": 0.0, "lowest_value": 0.0}
        
    if bookings.empty:
        return {"total_revenue": 0.0, "average_value": 0.0, "highest_value": 0.0, "lowest_value": 0.0}
        
    confirmed_bookings = bookings[bookings['status'].astype(str).str.strip() == 'Confirmed']
    if confirmed_bookings.empty:
        return {"total_revenue": 0.0, "average_value": 0.0, "highest_value": 0.0, "lowest_value": 0.0}
        
    # Convert prices to numeric, forcing errors to NaN, then dropping NaNs to be safe
    prices = pd.to_numeric(confirmed_bookings['total_price'], errors='coerce').dropna()
    
    if prices.empty:
        return {"total_revenue": 0.0, "average_value": 0.0, "highest_value": 0.0, "lowest_value": 0.0}
        
    return {
        "total_revenue": prices.sum(),
        "average_value": prices.mean(),
        "highest_value": prices.max(),
        "lowest_value": prices.min()
    }

def generate_room_occupancy_report():
    """
    Calculates room occupancy based on today's date and confirmed bookings.
    """
    try:
        rooms = get_all_rooms()
        bookings = get_all_bookings()
    except Exception:
        return {"total_rooms": 0, "occupied_rooms": 0, "available_rooms": 0, "occupancy_rate": 0.0}
    
    total_rooms = len(rooms) if not rooms.empty else 0
    if total_rooms == 0:
        return {"total_rooms": 0, "occupied_rooms": 0, "available_rooms": 0, "occupancy_rate": 0.0}
        
    occupied_rooms = set()
    today = str(date.today())
    
    if not bookings.empty:
        confirmed_bookings = bookings[bookings['status'].astype(str).str.strip() == 'Confirmed']
        for _, booking in confirmed_bookings.iterrows():
            check_in = str(booking['check_in_date']).strip()
            check_out = str(booking['check_out_date']).strip()
            # Room is occupied if today is on or after check-in, and strictly before check-out
            if check_in <= today < check_out:
                occupied_rooms.add(str(booking['room_id']).strip())
                
    num_occupied = len(occupied_rooms)
    num_available = total_rooms - num_occupied
    occupancy_rate = (num_occupied / total_rooms) * 100
    
    return {
        "total_rooms": total_rooms,
        "occupied_rooms": num_occupied,
        "available_rooms": num_available,
        "occupancy_rate": occupancy_rate
    }

def generate_customer_statistics():
    """
    Analyzes customer data to find total customers and the top booking customer.
    """
    try:
        customers = get_all_customers()
        bookings = get_all_bookings()
    except Exception:
        return {"total_customers": 0, "top_customer_name": "N/A", "top_customer_bookings": 0}
    
    total_customers = len(customers) if not customers.empty else 0
    if total_customers == 0:
        return {"total_customers": 0, "top_customer_name": "N/A", "top_customer_bookings": 0}
        
    if bookings.empty:
        return {"total_customers": total_customers, "top_customer_name": "N/A", "top_customer_bookings": 0}
        
    confirmed_bookings = bookings[bookings['status'].astype(str).str.strip() == 'Confirmed']
    if confirmed_bookings.empty:
        return {"total_customers": total_customers, "top_customer_name": "N/A", "top_customer_bookings": 0}
        
    # Count occurrences of each customer ID in confirmed bookings
    booking_counts = confirmed_bookings['customer_id'].astype(str).str.strip().value_counts()
    
    if booking_counts.empty:
        return {"total_customers": total_customers, "top_customer_name": "N/A", "top_customer_bookings": 0}
        
    top_customer_id = booking_counts.index[0]
    top_customer_bookings = int(booking_counts.iloc[0])
    
    # Resolve customer name from ID
    top_customer_name = "Unknown"
    matching_customer = customers[customers['customer_id'].astype(str).str.strip() == top_customer_id]
    if not matching_customer.empty:
        top_customer_name = matching_customer['name'].iloc[0]
        
    return {
        "total_customers": total_customers,
        "top_customer_name": top_customer_name,
        "top_customer_bookings": top_customer_bookings
    }
