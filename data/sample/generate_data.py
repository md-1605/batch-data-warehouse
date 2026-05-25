import csv
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_CUSTOMERS = 1000
NUM_PRODUCTS  = 200
NUM_ORDERS    = 5000

CATEGORIES = ["Electronics", "Clothing", "Books", "Home & Kitchen", "Sports", "Beauty"]
CITIES     = ["Mumbai", "Delhi", "Chennai", "Bangalore", "Hyderabad", "Pune", "Kolkata"]
STATUSES   = ["delivered", "shipped", "cancelled", "returned", "pending"]

def generate_customers():
    rows = []
    for i in range(1, NUM_CUSTOMERS + 1):
        rows.append({
            "customer_id": f"C{i:04d}",
            "name":        f"Customer_{i}",
            "email":       f"customer{i}@example.com",
            "city":        random.choice(CITIES),
            "signup_date": (datetime(2021, 1, 1) + timedelta(days=random.randint(0, 1000))).strftime("%Y-%m-%d"),
            "is_premium":  random.choice([True, False])
        })
    return rows

def generate_products():
    rows = []
    for i in range(1, NUM_PRODUCTS + 1):
        category = random.choice(CATEGORIES)
        rows.append({
            "product_id": f"P{i:04d}",
            "name":       f"{category}_Product_{i}",
            "category":   category,
            "price":      round(random.uniform(10, 5000), 2),
            "stock":      random.randint(0, 500)
        })
    return rows

def generate_orders(customers, products):
    rows = []
    for i in range(1, NUM_ORDERS + 1):
        customer = random.choice(customers)
        product  = random.choice(products)
        quantity = random.randint(1, 5)
        rows.append({
            "order_id":     f"O{i:05d}",
            "customer_id":  customer["customer_id"],
            "product_id":   product["product_id"],
            "quantity":     quantity,
            "total_amount": round(float(product["price"]) * quantity, 2),
            "order_date":   (datetime(2022, 1, 1) + timedelta(days=random.randint(0, 730))).strftime("%Y-%m-%d"),
            "status":       random.choice(STATUSES)
        })
    return rows

def write_csv(filename, rows):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Generated {filename} ({len(rows)} rows)")

if __name__ == "__main__":
    customers = generate_customers()
    products  = generate_products()
    orders    = generate_orders(customers, products)

    write_csv("data/sample/customers.csv", customers)
    write_csv("data/sample/products.csv",  products)
    write_csv("data/sample/orders.csv",    orders)

    print("All sample data generated successfully!")