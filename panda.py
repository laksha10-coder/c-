import pandas as pd
import numpy as np

# Load your file (change file name if needed)
data = pd.read_csv("natural_gas_prices.csv")

# Fix column names (IMPORTANT)
data.columns = ['Date', 'Price']

# Convert data types
data['Date'] = pd.to_datetime(data['Date'])
data['Price'] = data['Price'].astype(float)

# Sort data
data = data.sort_values(by='Date')

# Convert dates to numbers
data['Days'] = (data['Date'] - data['Date'].min()).dt.days


def get_price(input_date):
    input_date = pd.to_datetime(input_date)
    input_days = (input_date - data['Date'].min()).days

    # Interpolation (inside range)
    if data['Date'].min() <= input_date <= data['Date'].max():
        price = np.interp(input_days, data['Days'], data['Price'])
        return round(float(price), 2)

    # Extrapolation (future)
    else:
        slope, intercept = np.polyfit(data['Days'], data['Price'], 1)
        price = slope * input_days + intercept
        return round(float(price), 2)


# Test
print(get_price("2022-06-15"))  # between dates
print(get_price("2025-01-01"))  # future