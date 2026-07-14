def calculate_tip(bill, tip_percent):
    tip_amount = bill * tip_percent / 100
    total = bill + tip_amount
    return tip_amount, total

calculate_tip(100, 15)  # Output: (15.0, 115.0)
print(calculate_tip(100, 15))  # Output: (15.0, 115.0)