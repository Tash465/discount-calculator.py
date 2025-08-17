# Function to calculate the price after discount
def calculate_discount(price, discount_percent):
    # Only give a discount if it's 20% or more
    if discount_percent >= 20:
        # Work out how much money the discount takes off
        discount_amount = price * (discount_percent / 100)
        # Subtract the discount from the original price
        final_price = price - discount_amount
        return final_price  # Send back the new discounted price
    else:
        # If the discount is less than 20%, no discount is applied
        return price

# --- Main program starts here ---

# Ask the user to type in the price of the item
original_price = float(input("Enter the original price of the item: "))

# Ask the user to type in the discount percentage
discount_percentage = float(input("Enter the discount percentage: "))

# Use our function to calculate the final price
final_price = calculate_discount(original_price, discount_percentage)

# Show the user the result
if final_price < original_price:
    # Discount was applied
    print(f"The final price after applying the discount is: ${final_price:.2f}")
else:
    # No discount because it was less than 20%
    print(f"No discount applied. The original price is: ${original_price:.2f}")
