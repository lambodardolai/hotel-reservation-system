# Testing Guide

This document provides a comprehensive guide for manually verifying the functionality and stability of the Hotel Reservation System CLI.

## Prerequisites
* Ensure that Pandas is installed (`pip install pandas`).
* The system uses three CSV files (`data/rooms.csv`, `data/customers.csv`, `data/bookings.csv`). If these do not exist, the system will automatically create them.

---

## Test Scenarios

Run the application with `python main.py`. Perform the following tests from the Main Menu.

### 1. View All Rooms
* **Action:** Select option `1`.
* **Expected Output:** A cleanly formatted table of all rooms in the system.
* **Error Condition:** If `data/rooms.csv` is missing or empty, the system should print `No records found.` without crashing.

### 2. Search Available Rooms
* **Action:** Select option `2`.
  * Check-in: `2026-08-01`
  * Check-out: `2026-08-05`
  * Room Type: *(Press Enter)*
* **Expected Output:** A list of all rooms currently available in that date range.
* **Error Condition 1:** Enter an invalid date like `08-01-2026`. 
  * **Expected Output:** `[Error] Invalid date format... Please use YYYY-MM-DD`.
* **Error Condition 2:** Enter a check-out date *before* the check-in date. 
  * **Expected Output:** `[Error] Check-out date must be after check-in date.`

### 3. View All Customers
* **Action:** Select option `3`.
* **Expected Output:** A table of all registered customers.
* **Error Condition:** If empty, it should say `No records found.`.

### 4. Add New Customer
* **Action:** Select option `4`.
  * Name: `John Doe`
  * Email: `john@example.com`
  * Phone: `555-1234`
* **Expected Output:** `[Success] Customer registered successfully with ID: C1`
* **Error Condition 1:** Leave any field blank and press Enter.
  * **Expected Output:** `[Error] Customer name cannot be empty.`
* **Error Condition 2:** Run the test again and type `john@example.com`.
  * **Expected Output:** `[Error] A customer with email 'john@example.com' already exists.`

### 5. View All Bookings
* **Action:** Select option `5`.
* **Expected Output:** A table of all historical and active bookings.

### 6. Create New Booking
* **Action:** Select option `6`.
  * Customer ID: `C1`
  * Room ID: `R101` *(Ensure R101 exists from Option 1)*
  * Check-in: `2026-08-01`
  * Check-out: `2026-08-05`
* **Expected Output:** `[Success] Booking created successfully! Booking ID: B1`
* **Error Condition 1 (Double Booking):** Try to create another booking for room `R101` on the same exact dates.
  * **Expected Output:** `[Error] Room 'R101' is not available between 2026-08-01 and 2026-08-05.`
* **Error Condition 2:** Use an invalid Customer ID `C999`.
  * **Expected Output:** `[Error] Customer with ID 'C999' does not exist.`

### 7. Cancel a Booking
* **Action:** Select option `7`.
  * Booking ID: `B1`
* **Expected Output:** `[Success] Booking 'B1' has been cancelled successfully.`
* **Error Condition 1:** Try to cancel `B1` again.
  * **Expected Output:** `[Error] Booking ID 'B1' is already cancelled.`
* **Error Condition 2:** Enter a non-existent Booking ID `B99`.
  * **Expected Output:** `[Error] Booking ID 'B99' not found.`

### 8. Reports & Analytics
* **Action:** Select option `8` to enter the Reports Menu.
* **8.1 Booking Summary:** Select `1`.
  * **Expected Output:** Prints accurate counts of Total, Confirmed, and Cancelled bookings.
* **8.2 Revenue Report:** Select `2`.
  * **Expected Output:** Prints the total revenue derived *only* from Confirmed bookings.
* **8.3 Room Occupancy:** Select `3`.
  * **Expected Output:** Prints accurate availability based on the current real-world date.
* **8.4 Customer Statistics:** Select `4`.
  * **Expected Output:** Accurately identifies the customer with the highest number of bookings.

### 9. Exit
* **Action:** Select option `9`.
* **Expected Output:** Exits the program cleanly (`Goodbye!`).

### 10. General Menu Handling
* **Action:** At any menu prompt, enter an invalid letter like `abc`.
* **Expected Output:** `[Invalid Choice] Please select a number...` without crashing.
