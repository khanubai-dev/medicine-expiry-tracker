# Medicine Expiry Tracker

This project helps identify medicines that are close to expiry. It reads a simple CSV file containing medicine names and the number of days until they expire, and lists those that are about to expire.

## Files
- **expiry_data.csv** – Sample dataset of medicines and their expiry days.
- **expiry_tracker.py** – Python script that:
  - Loads the expiry data using pandas.
  - Filters medicines with fewer than 30 days until expiration.
  - Prints a list of medicines nearing expiry.

## How to Run
1. Make sure Python and the `pandas` library are installed.
2. Place `expiry_data.csv` and `expiry_tracker.py` in the same directory.
3. Execute the script:
   ```bash
   python expiry_tracker.py
   ```
4. The script will output medicines that are expiring soon.

This basic tool illustrates how simple data processing can assist pharmacy managers in preventing stock of expired medicines.
