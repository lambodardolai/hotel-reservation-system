import pandas as pd
from utils import load_csv, save_csv, generate_id

# Define the columns that represent a customer in our customers.csv file
CUSTOMER_COLUMNS = ['customer_id', 'name', 'email', 'phone']

def load_customers():
    """
    Safely load the customers DataFrame from data/customers.csv.
    """
    return load_csv('customers.csv', CUSTOMER_COLUMNS)

def get_all_customers():
    """
    Retrieve all registered customers from the database.
    """
    return load_customers()

def add_customer(name, email, phone):
    """
    Registers a new customer in the system.
    
    Parameters:
        name (str): The name of the customer
        email (str): The email address of the customer (must be unique)
        phone (str): The contact phone number
        
    Returns:
        customer_id (str): The unique ID generated for the customer (e.g. 'C3')
        
    Raises:
        ValueError: If any input field is empty or if the email is already in use.
    """
    # Remove any leading or trailing spaces from the inputs
    name = name.strip()
    email = email.strip()
    phone = phone.strip()
    
    # Validation: Ensure no field is left blank
    if not name:
        raise ValueError("Customer name cannot be empty.")
    if not email:
        raise ValueError("Customer email cannot be empty.")
    if not phone:
        raise ValueError("Customer phone cannot be empty.")
        
    # Load all existing customers to perform validations and append to
    customers_df = load_customers()
    
    # Validation: Ensure the email is unique (case-insensitive)
    # We use Pandas vectorization to check if the email already exists in the database
    if not customers_df.empty and 'email' in customers_df.columns:
        existing_emails = customers_df['email'].dropna().astype(str).str.strip().str.lower()
        if email.lower() in existing_emails.values:
            raise ValueError(f"A customer with email '{email}' already exists.")
            
    # Generate the next unique customer ID (e.g., 'C1', 'C2', 'C3')
    customer_id = generate_id('C', customers_df, 'customer_id')
    
    # Create a temporary DataFrame with the new customer's information
    new_record = pd.DataFrame([{
        'customer_id': customer_id,
        'name': name,
        'email': email,
        'phone': phone
    }])
    
    # Append the new customer record to the existing customers DataFrame
    customers_df = pd.concat([customers_df, new_record], ignore_index=True)
    
    # Save the updated customers DataFrame back to customers.csv
    save_csv(customers_df, 'customers.csv')
    
    # Return the newly generated ID so the user knows what it is
    return customer_id
