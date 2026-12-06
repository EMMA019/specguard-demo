"""Cart pricing: subtotal, discount, tax."""


def discounted_total(prices, discount_rate):
    # Bug: the discount is applied per item with truncation,
    # so the total drifts from the receipt total.
    discounted = sum(int(p * (1 - discount_rate)) for p in prices)
    return discounted


def taxed_total(prices, discount_rate, tax_rate):
    return int(discounted_total(prices, discount_rate) * (1 + tax_rate))
