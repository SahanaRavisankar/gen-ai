def calculate_total(prices):
    price = 0
    for p in prices:
        price += p
    return price

def apply_tax(amount):
    return amount + (amount * 0.05)