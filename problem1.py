# 1.You have a CSV file with 10,000 rows of e-commerce orders containing order_id, customer_id, product, quantity, and price. 
# Write a Python script that reads the file, groups orders by customer_id, calculates the total amount spent per customer, 
# and outputs the top 3 highest-spending customers.



import csv
from collections import defaultdict

sample_data = [
    ["order_id","customer_id","product","quantity","price"],
    [1,"100","Mobile", 5, 10000],
    [2,"101","Laptop", 4, 50000],
    [3,"102","Mouse", 3, 299],
    [4,"103","Keyboard", 3, 500],
    [5,"104","Monitor", 4, 30000],
    [6,"105","Headphones", 3, 1400],
    [7,"106","Laptop", 4, 50000]
]

CSV_FILE = "orders.csv"


with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(sample_data)

print(f"Sample CSV created: {CSV_FILE}\n")

customer_totals = defaultdict(float)

with open(CSV_FILE, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total = int(row["quantity"]) * float(row["price"])
        customer_totals[row["customer_id"]] += total


top_3 = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:3]

print(f"{'Rank':<6} {'Customer ID':<15} {'Total Spent':>12}")
print("_" * 35)

for rank, (customer_id, total) in enumerate(top_3, start=1):
    print(f"#{rank:<6} {customer_id:<15} ${total:>11,.2f}")