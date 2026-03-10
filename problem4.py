# 2.Your code reads a dirty CSV file containing e-commerce orders, validates each row by checking
# for missing or non-numeric values in customer_id, quantity, and price, skips and logs any invalid 
# rows to a skipped_rows.log file with the reason, then calculates the total amount spent per valid 
# customer and displays the top 5 highest-spending customers in a ranked table.

import csv
from collections import defaultdict


sample_data = [
    ["order_id", "customer_id", "product", "quantity", "price"],
    [1, "100", "Mobile", 5, 10000],
    [2, "101", "Laptop", "", 50000],
    [3, "102", "Mouse", 3, 299],
    [4, "103", "Keyboard", "ab", 500],
    [5, "", "Monitor", 4, 30000],
    [6, "105", "Headphones", 3, 1400],
    [7, "106", "Laptop", 4, "N/A"]
]

CSV_FILE = "orders_dirty.csv"
LOG_FILE = "skipped_rows.log"


with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(sample_data)

print(f"Dirty CSV created: {CSV_FILE}\n")

customer_totals = defaultdict(float)
skipped_rows = []

with open(CSV_FILE, newline="") as f:
    reader = csv.DictReader(f)

    for row_num, row in enumerate(reader, start=2):

        customer_id = (row.get("customer_id") or "").strip()
        quantity_val = (row.get("quantity") or "").strip()
        price_val = (row.get("price") or "").strip()


        if not customer_id:
            skipped_rows.append((row_num, row, "Missing customer_id"))
            continue

        if not quantity_val:
            skipped_rows.append((row_num, row, "Missing quantity"))
            continue

        if not price_val:
            skipped_rows.append((row_num, row, "Missing price"))
            continue

        try:
            quantity = int(quantity_val)
            price = float(price_val)
        except ValueError as e:
            skipped_rows.append((row_num, row, f"Non-numeric value > {e}"))
            continue

        if quantity < 0 or price < 0:
            skipped_rows.append((row_num, row, "Negative quantity or price"))
            continue


        customer_totals[customer_id] += quantity * price


with open(LOG_FILE, "w") as log:
    log.write(f"{'='*55}\n")
    log.write(f"  SKIPPED ROWS REPORT — {len(skipped_rows)} row(s) skipped\n")
    log.write(f"{'='*55}\n\n")

    for row_num, row, reason in skipped_rows:
        log.write(f"  Row {row_num:>3}: {reason}\n")
        log.write(f"          Data -> {row}\n\n")


print(f"WARNING: {len(skipped_rows)} row(s) skipped - see '{LOG_FILE}' for details:\n")

for row_num, _, reason in skipped_rows:
    print(f"   Row {row_num}: {reason}")


top_5 = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:5]

print("\n" + "-"*35)
print(f"{'Rank':<6} {'Customer ID':<15} {'Total Spent':>12}")
print("-"*35)

for rank, (customer_id, total) in enumerate(top_5, start=1):
    print(f"#{rank:<5} {customer_id:<15} ${total:>11,.2f}")