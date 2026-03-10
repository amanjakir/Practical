import csv
from collections import defaultdict

sample_data = [
    ["order_id", "customer_id", "product", "quantity", "price"],
    [1,"100","Mobile", 5, 10000],
    [2,"101","Laptop", 4, 50000],
    [3,"102","Mouse", 3, 299],
    [4,"103","Keyboard", 3, 500],
    [5,"104","Monitor", 4, 30000],
    [6,"105","Headphones", 3, 1400],
    [7,"106","Laptop", 4, 50000],
    [2,"101","Laptop", 4, 50000],
    [3,"102","Mouse", 3, 299],
    [4,"103","Keyboard", 3, 500],
]

CSV_FILE = "order.csv"


with open(CSV_FILE, "w", newline="") as f:
    csv.writer(f).writerows(sample_data)

print(f"Sample CSV created: {CSV_FILE}\n")

spend_by_customer_product = defaultdict(float)

with open(CSV_FILE, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        try:
            quantity = int(row["quantity"])
            price = float(row["price"])
        except ValueError:
            continue

        key = (row["customer_id"], row["product"])
        spend_by_customer_product[key] += quantity * price


filtered = {
    (cust, prod): total
    for (cust, prod), total in spend_by_customer_product.items()
    if total > 500
}

sorted_results = sorted(filtered.items(), key=lambda x: x[1], reverse=True)

print("Customers who spent MORE than $500 on a single product:\n")
print(f"{'#':<5} {'Customer':<12} {'Product':<15} {'Total Spent':>12}")
print("-" * 47)

for rank, ((customer_id, product), total) in enumerate(sorted_results, start=1):
    print(f"{rank:<5} {customer_id:<12} {product:<15} ${total:>11,.2f}")

print("\n" + "-" * 47)
print("Per-Customer Breakdown (spend > $500 only):\n")

customer_summary = defaultdict(list)

for (customer_id, product), total in sorted_results:
    customer_summary[customer_id].append((product, total))

for customer_id, products in sorted(customer_summary.items()):
    print(f" Customer {customer_id}:")
    for product, total in products:
        print(f"   {product:<15} ${total:,.2f}")
    print()