# Electricity Bill Calculator with Discount

# Accept number of units from the user
units = float(input("Enter the number of units consumed: "))

# Rate per unit
rate = 5.0

# Calculate initial bill
bill = units * rate

# Apply discount if applicable
if bill > 1000:
    discount = bill * 0.10
    final_bill = bill - discount
    print(f"\nOriginal Bill: ₹{bill:.2f}")
    print(f"Discount Applied: ₹{discount:.2f}")
else:
    final_bill = bill
    print(f"\nNo discount applied. Bill: ₹{bill:.2f}")

# Display final bill
print(f"Total Payable Amount: ₹{final_bill:.2f}")