# Read the number of units consumed from input
units = int(input())

# Initialize the bill amount
bill = 0

# Calculate the bill based on the slab rates
if units <= 100:
    bill = units * 4
elif units <= 200:
    # First 100 units at ₹4 + remaining units at ₹5
    bill = 100 * 4 + (units - 100) * 5
elif units <= 300:
    # First 100 units at ₹4 + next 100 units at ₹5 + remaining units at ₹6
    bill = 100 * 4 + 100 * 5 + (units - 200) * 6
elif units <= 400:
    # First 100 units at ₹4 + next 100 at ₹5 + next 100 at ₹6 + remaining at ₹7
    bill = 100 * 4 + 100 * 5 + 100 * 6 + (units - 300) * 7
else:
    # Bill for the first 400 units + remaining units at ₹8
    bill = 100 * 4 + 100 * 5 + 100 * 6 + 100 * 7 + (units - 400) * 8

# Apply a 10% surcharge on the calculated bill
surcharge = 0.10 * bill
final_bill = bill + surcharge

# Print the final bill rounded to one decimal place
print(round(final_bill, 1))
