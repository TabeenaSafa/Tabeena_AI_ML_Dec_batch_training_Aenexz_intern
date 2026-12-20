# Question 3: Online Shopping Discount Eligibility

# Accept the order amount and membership status from the user
order_amount = float(input("Enter the order amount: "))
membership_status = input("Are you a member? (yes/no): ").strip().lower()

# Validate the order amount and membership status
if order_amount < 0 or order_amount > 100000:
    print("Invalid order: Order amount must be between 0 and 100000.")
elif membership_status != "yes" and membership_status != "no":
    print("Invalid membership status: Please enter 'yes' or 'no'.")
else:
    # Determine the discount percentage
    if order_amount >= 5000:
        discount_percentage = 15
        eligibility_status = "Eligible for 15% discount"
    elif membership_status == "yes" and 2000 <= order_amount < 5000:
        discount_percentage = 10
        eligibility_status = "Eligible for 10% discount"
    else:
        discount_percentage = 0
        eligibility_status = "Not eligible for discount"

    # Calculate the discount and final payable amount
    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount

    # Display the result
    print("Original amount: Rs.", order_amount)
    print("Discount percentage:", discount_percentage, "%")
    print("Discount amount: Rs.", discount_amount)
    print("Final payable amount: Rs.", final_amount)
    print("Eligibility status:", eligibility_status)
