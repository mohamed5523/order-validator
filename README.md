# order-validator

A small Python tool that checks Nile Gadgets daily orders against the shop rules, rejects the bad ones with a reason and prints a summary report.

## How to run

From the project folder:

```
python main.py
```

On macOS or Linux use `python3` if `python` does not work. To run the known-case checks:

```
python checks.py
```

## Expected output

```
Nile Gadgets order report
Orders checked: 10
Valid orders: 5
Rejected orders: 5
Paid revenue: 399.5

Valid orders per status:
  paid: 2
  shipped: 1
  pending: 1
  cancelled: 1

Valid orders per size:
  large: 1
  medium: 1
  small: 3

Rejected orders:
  B003: quantity must be more than 0, got 0
  B004: invalid literal for int() with base 10: 'three'
  B006: missing field 'price'
  B007: price must be more than 0, got -10.0
  B008: status 'refunded' is not allowed
```

## Files

- `validator.py` - the shop rules: `ALLOWED_STATUSES`, `validate_order`, `classify_order` and `summarize`
- `main.py` - the 10 sample orders, the loop with error handling and the printed report
- `checks.py` - known cases worked out by hand, each line prints True or False
- `.gitignore` - keeps `__pycache__/`, `.venv/` and `.env` out of Git

## Debugging note

The first time I ran main.py it stopped with a traceback ending in `KeyError: 'price'`. Reading the traceback from the bottom up showed the exception type and the line `price = float(order["price"])` in validate_order, which failed on order B006 because it has no price key and main() only caught ValueError. I added a separate `except KeyError` clause that records "missing field 'price'" as the reason, and now all 10 orders are checked without a crash.

I used Claude only to help me understand the KeyError traceback and to suggest boundary values for my checks.
