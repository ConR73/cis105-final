# ============================================================
# Keystone Coffee Supply - Order Tracker
# Written by Jonathan Waidell, 2026. Last edited "Today".
# Fixed Program and added customer search.
# ============================================================

TAX = 0.06          # PA sales tax
DISCOUNT = 0.10     # loyalty members save 10%

orders = [
    {"id": 101, "customer": "Ava Nguyen",  "item": "Coffee Beans 1lb", "qty": 3, "price": 12.50, "member": True,  "address": "12 Rose St"},
    {"id": 102, "customer": "Ben Carter",  "item": "Cold Brew Kit",    "qty": 1, "price": 34.99, "member": False, "address": "8 Hill Ave"},
    {"id": 103, "customer": "Cara Diaz",   "item": "Espresso Beans 1lb","qty": 2, "price": 15.75, "member": True,  "address": "441 Pine Rd"},
    {"id": 104, "customer": "Dan Okafor",  "item": "French Press",     "qty": 1, "price": 27.00, "member": False, "address": "9 Elm Blvd"},
]

inventory = [
    {"item": "Coffee Beans 1lb",   "stock": 42, "reorder_at": 10},
    {"item": "Cold Brew Kit",      "stock": 15, "reorder_at": 5},
    {"item": "Espresso Beans 1lb", "stock": 22, "reorder_at": 8},
    {"item": "French Press",       "stock": 3,  "reorder_at": 5},
]

## ----- Calculation Functions -----------

def calculate_order_total(order):
    """Calculate an order's total after any member discount and sales tax."""
    subtotal = order["qty"] * order["price"]

    if order["member"]:
        subtotal *= 1 - DISCOUNT

    return subtotal * (1 + TAX)


def find_orders(customer):
    """Return orders whose customer name contains the search text."""
    search_text = customer.strip().casefold()
    if not search_text:
        return []

    return [
        order for order in orders
        if search_text in order["customer"].casefold()
    ]

# ---------- Daily totals ----------
grand_total = 0
for order in orders:
    order_total = calculate_order_total(order)
    grand_total += order_total
    print("Order", order["id"], "-", order["customer"], "- $" + str(round(order_total, 2)))

print("Grand total: $" + str(round(grand_total, 2)))
if orders:
    average_order = grand_total / len(orders)
    print("Average order: $" + str(round(average_order, 2)))
else:
    print("Average order: $0.00")

# ---------- Customer search ----------
print()
print("--- Customer Search ---")
search_name = "ava"  # Example of a partial, case-insensitive search
matching_orders = find_orders(search_name)
print("Search results for:", search_name)
if matching_orders:
    for order in matching_orders:
        order_total = calculate_order_total(order)
        print("Order", order["id"], "-", order["customer"], "-", order["item"], "- $" + str(round(order_total, 2)))
else:
    print("No matching orders found.")

# ---------- Receipts ----------
print()
print("--- Receipts ---")
for order in orders:
    print("Ship to:", order["customer"], ",", order["address"])

# ---------- Low stock report ----------
print()
print("--- Low Stock ---")
low_stock_found = False
for inventory_item in inventory:
    if inventory_item["stock"] < inventory_item["reorder_at"]:
        print("REORDER:", inventory_item["item"], "- only", inventory_item["stock"], "left")
        low_stock_found = True
if not low_stock_found:
    print("All stock levels look fine.")
