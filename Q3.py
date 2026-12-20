# Task 1: Accept the order amount and membership status from the user
amount = float(input("Enter the order amount (₹): "))
membership = input("Are you a member? (yes/no): ")

# Task 2: Normalize the membership input so case and extra spaces don't matter
membership = membership.strip().lower()

# Task 3: Validate the order amount and membership input using Boolean expressions
is_valid_amount = 0 <= amount <= 100000
is_member = membership == "yes"
is_valid_membership = membership in ("yes", "no")

if not is_valid_amount:
    print("Invalid order: amount must be between ₹0 and ₹1,00,000.")
elif not is_valid_membership:
    print("Invalid input: membership must be 'yes' or 'no'.")
else:
    # Task 4: Determine the discount percentage with conditional statements
    if amount >= 5000:
        discount_rate = 0.15
    elif is_member and amount >= 2000:
        # Here the amount is already known to be below 5000
        discount_rate = 0.10
    else:
        discount_rate = 0

    discount_amount = amount * discount_rate
    final_amount = amount - discount_amount
    status = "Eligible" if discount_rate > 0 else "Not eligible"

    # Task 5: Display the results
    print(f"Original amount: ₹{amount:,.2f}")
    print(f"Discount amount: ₹{discount_amount:,.2f}")
    print(f"Final payable amount: ₹{final_amount:,.2f}")
    print(f"Eligibility status: {status}")
