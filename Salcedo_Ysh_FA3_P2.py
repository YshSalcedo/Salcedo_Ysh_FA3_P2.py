# Get the user's input for days late
# Store as string first to validate before converting
days_input = input("How many days late? ")

# First validation: Check if input is blank
# This prevents the program from crashing when user enters nothing
if days_input == "":
    print("You did not enter anything. Please enter a whole number.")
    exit()

# Second validation: Check if input contains only digits (whole number)
# Using isdigit() ensures the input is a valid integer
if not days_input.isdigit():
    print("That is not a whole number. Please enter digits only.")
    exit()

# Convert to integer now that validation passed
days = int(days_input)

# Third validation: Check if days are within allowed range (0 to 30)
# This enforces the business rule that books cannot be more than 30 days late
if days > 30:
    print("Days late cannot exceed 30. Please enter a number from 0 to 30.")
    exit()

# Get reference book status from user
reference_input = input("Is it a reference book? (yes/no) ")

# First selection structure: Calculate base fee based on days late
# We use 3 branches: days == 0, 1-7 days, and more than 7 days
# This follows the fee schedule: 0 days = free, 1-7 days = 5 per day, >7 days = flat 50
if days == 0:
    fee = 0
elif days <= 7:  # This covers 1 to 7 days
    fee = 5 * days
else:  # days > 7 (and <= 30 due to validation)
    fee = 50

# Second selection structure: Apply reference book multiplier
# We use 2 branches: reference book (yes) or not (no)
# This doubles the fee for reference books as per the rules
if reference_input == "yes":
    fee = fee * 2
    reference_book = "yes"
else:
    reference_book = "no"

# Print all results with clear labels for each value
print("Days late:", days)
print("Reference book:", reference_book)
print("Fee to pay:", fee)
