import os
import pandas as pd
from datetime import datetime

# Define where our 'data' folder is located.
# os.path.dirname(os.path.abspath(__file__)) finds the folder where this script is saved.
# os.path.join combines that folder path with the name 'data' to make a valid path.
CURRENT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
DATA_DIRECTORY = os.path.join(CURRENT_DIRECTORY, 'data')

def get_data_path(filename):
    """
    Returns the absolute path to a file inside the data/ folder.
    Creates the data/ folder first if it does not exist yet.
    """
    # Create the data folder if it is missing
    os.makedirs(DATA_DIRECTORY, exist_ok=True)
    # Join the data folder path with the filename
    full_path = os.path.join(DATA_DIRECTORY, filename)
    return full_path

def load_csv(filename, columns):
    """
    Loads a CSV file and returns it as a table (Pandas DataFrame).
    If the file does not exist, it creates a new empty one with the required columns.
    """
    path_to_file = get_data_path(filename)
    
    # Check if the file exists on the computer
    file_exists = os.path.exists(path_to_file)
    
    if file_exists == False:
        # Create an empty table with our column headers
        empty_table = pd.DataFrame(columns=columns)
        # Save it to disk as a CSV file
        empty_table.to_csv(path_to_file, index=False)
        return empty_table
        
    try:
        # Load the CSV file into a table
        loaded_table = pd.read_csv(path_to_file)
        
        # Make sure every column we need is inside the table.
        # If a column is missing, add it with empty values (None).
        for single_column in columns:
            if single_column not in loaded_table.columns:
                loaded_table[single_column] = None
                
        # Return the table with only our specified columns in the correct order
        cleaned_table = loaded_table[columns]
        return cleaned_table
        
    except Exception:
        # If the file is corrupted or completely empty of text,
        # create a new empty table with the correct columns.
        empty_table = pd.DataFrame(columns=columns)
        empty_table.to_csv(path_to_file, index=False)
        return empty_table

def save_csv(df, filename):
    """
    Saves a table (Pandas DataFrame) back to a CSV file in the data/ folder.
    """
    path_to_file = get_data_path(filename)
    # Save the table. We set index=False so it doesn't write row numbers (0, 1, 2...)
    df.to_csv(path_to_file, index=False)

def validate_date(date_str):
    """
    Checks if a text string is a valid date in the format YYYY-MM-DD (like "2026-07-15").
    If it is valid, returns a Python date object.
    If it is not valid, raises a ValueError error.
    """
    # Remove any extra spaces from the start and end of the string
    cleaned_date_str = date_str.strip()
    
    try:
        # Parse the string using the format Year-Month-Day
        parsed_datetime = datetime.strptime(cleaned_date_str, "%Y-%m-%d")
        # Extract only the date (without hours, minutes, or seconds)
        just_the_date = parsed_datetime.date()
        return just_the_date
    except ValueError:
        # If it fails to parse, raise a clear error message
        error_message = "Invalid date format '" + date_str + "'. Please use YYYY-MM-DD format (e.g. 2026-07-15)."
        raise ValueError(error_message)

def generate_id(prefix, df, id_col):
    """
    Generates the next ID in sequence.
    Example: if the prefix is 'C' and the table has IDs like 'C1' and 'C5',
    the next ID will be 'C6'.
    If the table is empty, it returns 'C1'.
    """
    # Check if the table is empty (has 0 rows)
    number_of_rows = len(df)
    if number_of_rows == 0:
        new_id = prefix + "1"
        return new_id
        
    # We will look for the highest number used after the prefix
    highest_number_found = 0
    
    # Loop through each row of the table one by one
    for index, row in df.iterrows():
        # Get the value from the ID column for this row
        raw_id_value = row[id_col]
        
        # If the value is empty or not text, skip it
        if pd.isnull(raw_id_value) == True:
            continue
            
        # Convert the value to a clean string
        id_string = str(raw_id_value).strip()
        
        # Check if this ID starts with our prefix (e.g. 'C')
        if id_string.startswith(prefix) == True:
            # Get only the characters after the prefix (e.g. from 'C12' we get '12')
            number_string = id_string[len(prefix):]
            
            try:
                # Convert the number string into an integer (whole number)
                number_value = int(number_string)
                # If this number is larger than the highest we've seen, update it
                if number_value > highest_number_found:
                    highest_number_found = number_value
            except ValueError:
                # If the characters after the prefix are not a number, ignore it
                pass
                
    # Add 1 to the highest number we found to get the next number
    next_number = highest_number_found + 1
    
    # Combine the prefix and the number (e.g. 'C' + '6' -> 'C6')
    new_id = prefix + str(next_number)
    return new_id
