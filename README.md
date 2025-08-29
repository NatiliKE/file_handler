🛒 Discount Calculator (Python)

This program calculates the final price of an item after applying a discount.
If the discount percentage is 20% or higher, the discount is applied.
Otherwise, the original price is returned.

📌 Features

Accepts user input for price and discount percentage.

Applies discount only if it is 20% or more.

Returns the final price formatted to two decimal places.

Includes unit tests for verifying correctness.

📝 Function Definition
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price  # No discount applied


Parameters:

price → Original price of the item (float).

discount_percent → Discount percentage (float).

Returns:

Discounted price if discount_percent >= 20.

Original price if discount is less than 20%.
