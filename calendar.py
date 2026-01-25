from datetime import datetime, timedelta
import pandas as pd

# Create a dataset with all days of 2026
start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 12, 31)

# Generate all dates
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

# Create a DataFrame with additional information
dataset_2026 = pd.DataFrame({
    'date': date_range,
    'day_of_week': date_range.strftime('%A'),
    'day': date_range.day,
    'month': date_range.month,
    'month_name': date_range.strftime('%B'),
    'week_number': date_range.isocalendar().week,
    'day_of_year': date_range.dayofyear
})

# Display the dataset
print(f"Total days in 2026: {len(dataset_2026)}")
print("\nFirst 10 days:")
print(dataset_2026.head(10))
print("\nLast 10 days:")
print(dataset_2026.tail(10))
print("\nDataset info:")
print(dataset_2026.info())

# Optional: Save to CSV
dataset_2026.to_csv('calendar_2026.csv', index=False)
print("\nDataset saved to 'calendar_2026.csv'")
