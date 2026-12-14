def calculate_total(price, discount=0.0, tax=0.13):
    price = price - (price * discount)
    price = price + (price * tax)
    return round(price, 2)

print(calculate_total(100))  # Default discount and tax
print(calculate_total(100, discount=0.10))
print(calculate_total(100, discount=0.2, tax=0.05))
print(calculate_total(100, discount=0.10, tax=0.05))  # With discount and tax



