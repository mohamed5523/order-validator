"""Rules for checking Nile Gadgets orders."""

ALLOWED_STATUSES = {"paid", "pending", "shipped", "cancelled"}


def validate_order(order):
    """Check one raw order and return a new cleaned dictionary.

    Raises ValueError when the quantity or the price is zero or negative,
    or when the status is not one the shop uses.
    """
    quantity = int(order["quantity"])
    price = float(order["price"])
    # normalise before comparing, "Paid " and "paid" are different strings
    status = order["status"].strip().lower()

    if quantity <= 0:
        raise ValueError(f"quantity must be more than 0, got {quantity}")
    if price <= 0:
        raise ValueError(f"price must be more than 0, got {price}")
    if status not in ALLOWED_STATUSES:
        raise ValueError(f"status '{status}' is not allowed")

    return {
        "order_id": order["order_id"],
        "quantity": quantity,
        "price": price,
        "status": status,
        "total": round(quantity * price, 2),
    }
