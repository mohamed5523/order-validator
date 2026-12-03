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


def classify_order(total):
    """Return 'large', 'medium' or 'small' for an order total."""
    # biggest limit first, Python stops at the first True condition
    if total >= 500:
        return "large"
    elif total >= 200:
        return "medium"
    else:
        return "small"


def summarize(valid_orders):
    """Return (paid_revenue, status_counts) for a list of cleaned orders."""
    paid_revenue = 0.0
    status_counts = {}
    for order in valid_orders:
        if order["status"] == "paid":
            paid_revenue = paid_revenue + order["total"]
        status_counts[order["status"]] = status_counts.get(order["status"], 0) + 1
    return round(paid_revenue, 2), status_counts
