import pandas as pd
import numpy as np
from datetime import datetime

# -----------------------------
# LOAD DATA
# -----------------------------
data = pd.read_csv("natural_gas_prices.csv")

# Fix column names
data.columns = ['Date', 'Price']

# Convert types
data['Date'] = pd.to_datetime(data['Date'])
data['Price'] = data['Price'].astype(float)

# Sort data
data = data.sort_values(by='Date')

# Convert date to numeric
data['Days'] = (data['Date'] - data['Date'].min()).dt.days


# -----------------------------
# PRICE FUNCTION
# -----------------------------
def get_price(input_date):
    input_date = pd.to_datetime(input_date)
    input_days = (input_date - data['Date'].min()).days

    # Interpolation
    if data['Date'].min() <= input_date <= data['Date'].max():
        price = np.interp(input_days, data['Days'], data['Price'])
        return float(price)

    # Extrapolation
    else:
        slope, intercept = np.polyfit(data['Days'], data['Price'], 1)
        price = slope * input_days + intercept
        return float(price)


# -----------------------------
# CONTRACT PRICING FUNCTION
# -----------------------------
def price_storage_contract(
    injection_dates,
    withdrawal_dates,
    quantities,
    storage_cost_per_month,
    max_volume
):
    
    total_profit = 0
    total_storage_cost = 0
    current_volume = 0

    for i in range(len(injection_dates)):

        buy_date = injection_dates[i]
        sell_date = withdrawal_dates[i]
        quantity = quantities[i]

        # Prices
        buy_price = get_price(buy_date)
        sell_price = get_price(sell_date)

        # Profit
        profit = (sell_price - buy_price) * quantity
        total_profit += profit

        # Storage duration
        d1 = datetime.strptime(buy_date, "%Y-%m-%d")
        d2 = datetime.strptime(sell_date, "%Y-%m-%d")
        months = (d2.year - d1.year) * 12 + (d2.month - d1.month)

        # Storage cost
        total_storage_cost += months * storage_cost_per_month

        # Capacity check
        current_volume += quantity
        if current_volume > max_volume:
            return "Error: Exceeds storage capacity"

    # Final value
    contract_value = total_profit - total_storage_cost
    return round(contract_value, 2)


# -----------------------------
# TEST EXAMPLE
# -----------------------------
value = price_storage_contract(
    injection_dates=["2023-05-01", "2023-06-01"],
    withdrawal_dates=["2023-12-01", "2024-01-01"],
    quantities=[500000, 500000],
    storage_cost_per_month=100000,
    max_volume=1000000
)

print("Contract Value:", value)