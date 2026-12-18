#pure function, no side effects
def discount_calculator(price, discount_percent):
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price

#impure function - modifies a glibal variable (side effect)

total_discounts_given = 0
def apply_discount(price, discount_percent):
    global total_discounts_given
    discount_amount = price * (discount_percent / 100)
    total_discounts_given += discount_amount
    return price - discount_amount

def discount_amount(price, discount_percent):
    discount_value = price * (discount_percent / 100)
    return discount_value

price = float(input(f"Enter amount of product: "))
discount = float(input(f"Enter discount percent here: "))

result = discount_amount(price, discount)

print("Discount amount:", result)
print("Final price:", price - result)



