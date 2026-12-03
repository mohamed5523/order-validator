"""Known-case checks for validator.py. Every line should print True.

The expected values below are worked out by hand, not copied from the program,
so a wrong rule or a wrong condition order shows up as False.
"""

import validator

# (a) 2 x 150.0 = 300.0
order = {"order_id": "T1", "quantity": "2", "price": "150.0", "status": "paid"}
print("a) total of 2 x 150.0 is 300.0:", validator.validate_order(order)["total"] == 300.0)

# (b) 500 is exactly on the limit, and the limit counts as large
print("b) classify_order(500) is large:", validator.classify_order(500) == "large")

# (c) 499.99 is under 500 but not under 200, so medium
print("c) classify_order(499.99) is medium:", validator.classify_order(499.99) == "medium")

# (d) quantity 0 is not more than 0, so validate_order must raise ValueError
try:
    validator.validate_order({"order_id": "T2", "quantity": "0", "price": "40", "status": "pending"})
    print("d) quantity 0 raises ValueError:", False)
except ValueError:
    print("d) quantity 0 raises ValueError:", True)

# (e) no orders: nothing paid and nothing to count, so (0.0, {})
print("e) summarize([]) is (0.0, {}):", validator.summarize([]) == (0.0, {}))

# (f) and (g) the other boundary: 200 is medium, 199.99 is small
print("f) classify_order(200) is medium:", validator.classify_order(200) == "medium")
print("g) classify_order(199.99) is small:", validator.classify_order(199.99) == "small")
