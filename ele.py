# Electricity Bill Calculator

# Accept number of units from the user
units = float(input("Enter the number of units consumed: "))

# Rate per unit
rate = 5.0

# Calculate total bill
bill = units * rate

# Display the result
print(f"\nTotal Electricity Bill: ₹{bill:.2f}")
