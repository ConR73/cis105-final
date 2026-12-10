# Keystone Coffee Supply – Order Tracker - CIS105-Final

## What the Program Does
A Python program that tracks customer orders and inventory. It calculates order totals, applies loyalty discounts and sales tax, displays receipts, reports low stock, and allows searches by customer name.

## How to Run
1. Make sure Python is installed.
2. Open a terminal in the folder containing the program.
3. Run:

```bash
python order_tracker_refactored.py
```

No additional libraries are required.

-*Program requires no inputs with the base example being "ava" for the search function which can be changed for real use*

## Bugs I found and Fixed

- **Loyalty members pricing bug:** the code was adding on an additional 10% fee for members instead of removing 10% of the cost, had to flip a "+" (plus) sign to a "-" (minus) sign
- **Average Spent bug:** the code was dividing the total spent by one less than the number of orders making the average order cost higher than it really was, had to get rid of a -1 in the amount it divided by
- **Crash Bug:** the code was trying to call "adress" instead of address, had to correct the spelling for the code to properly call the address
- **Stock Bug:** the code wasn't finding all of the stock in the list, had to get rid of a -1 in the number of times the program did the for loop -- now shows that French press is low in stock and needs to be reordered
## What I Changed

- **Refactoring:** Created `calculate_order_total(order)` to handle order calculations, including discounts and taxes. Improved variable names and simplified some loops.
- **Customer Search:** Added `find_orders(customer)`, which searches for full or partial customer names regardless of capitalization and returns matching orders. - thought it would be beneficial to not need exact names so if in a real world scenario a worker is searching up orders they don't have to worry about getting it exact
- **Example:** The program searches for `"ava"` to demonstrate finding Ava Nguyen's order.

