"""
Basic usage example for usdatasets

Run:
    python basic_usage.py
"""

import usdatasets as usd

print("=== usdatasets: Basic Usage Example ===\n")

# Load a dataset
print("Loading 'presidents' dataset...")
presidents = usd.load_dataset("presidents")

# Show basic information
print("\nFirst 5 rows:")
print(presidents.head())

print("\nDataset shape:")
print(presidents.shape)

print("\nColumn names:")
print(list(presidents.columns))

# Load another dataset
print("\nLoading 'crime_and_incarceration_by_state' dataset...")
crime_data = usd.load_dataset("crime_and_incarceration_by_state")

print("\nFirst 5 rows:")
print(crime_data.head())

print("\nDone.")
