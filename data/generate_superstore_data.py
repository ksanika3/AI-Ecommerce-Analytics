import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# ============================================================
# Generate Synthetic E-Commerce Superstore Dataset
# ============================================================

# Categories and their products
categories = {
    "Technology": ["Smartphones", "Laptops", "Tablets", "Headphones", "Cameras", "Smartwatches", "Printers", "Monitors"],
    "Furniture": ["Chairs", "Tables", "Bookshelves", "Cabinets", "Desks", "Sofas", "Beds", "Lamps"],
    "Office Supplies": ["Paper", "Pens", "Binders", "Notebooks", "Staplers", "Markers", "Scissors", "Tape"],
    "Clothing": ["T-Shirts", "Jeans", "Jackets", "Shoes", "Dresses", "Sweaters", "Shorts", "Accessories"],
    "Food & Beverages": ["Coffee", "Tea", "Snacks", "Bottled Water", "Juice", "Chocolate", "Cereal", "Energy Drinks"]
}

# Regions and their states
regions = {
    "East": ["New York", "Massachusetts", "Pennsylvania", "New Jersey", "Connecticut"],
    "West": ["California", "Washington", "Oregon", "Nevada", "Arizona"],
    "Central": ["Illinois", "Texas", "Ohio", "Michigan", "Indiana"],
    "South": ["Florida", "Georgia", "North Carolina", "Virginia", "Tennessee"]
}

# Customer segments
segments = ["Consumer", "Corporate", "Home Office"]
shipping_modes = ["Standard", "Express", "Same Day"]

products = []
for category, items in categories.items():
    for item in items:
        base_price = {
            "Technology": np.random.uniform(50, 1500),
            "Furniture": np.random.uniform(100, 800),
            "Office Supplies": np.random.uniform(5, 100),
            "Clothing": np.random.uniform(15, 200),
            "Food & Beverages": np.random.uniform(2, 50)
        }[category]
        products.append({
            "Product ID": f"PROD-{len(products)+1:04d}",
            "Product Name": item,
            "Category": category,
            "Sub-Category": item,
            "Unit Price": round(base_price, 2)
        })

products_df = pd.DataFrame(products)
products_df.to_csv("data/raw/superstore_products.csv", index=False)
print(f"✅ Created {len(products_df)} products")

# Generate customers
customers = []
first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth",
               "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen",
               "Christopher", "Lisa", "Daniel", "Nancy", "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra",
               "Donald", "Ashley", "Steven", "Kimberly", "Andrew", "Emily", "Paul", "Donna", "Joshua", "Michelle",
               "Kenneth", "Carol", "Kevin", "Amanda", "Brian", "Dorothy", "George", "Melissa", "Timothy", "Deborah"]

last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
              "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
              "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
              "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
              "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts"]

all_states = [state for states in regions.values() for state in states]

for i in range(500):
    region = random.choice(list(regions.keys()))
    state = random.choice(regions[region])
    customers.append({
        "Customer ID": f"CUST-{i+1:04d}",
        "Customer Name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "Segment": random.choice(segments),
        "Region": region,
        "State": state,
        "City": f"City_{state.replace(' ', '')}_{random.randint(1,20)}"
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv("data/raw/superstore_customers.csv", index=False)
print(f"✅ Created {len(customers_df)} customers")

# Generate orders (2 years of data)
start_date = datetime(2022, 1, 1)
end_date = datetime(2024, 12, 31)

orders = []
order_details = []

for order_id in range(1, 5001):
    # Random date between start and end
    random_days = random.randint(0, (end_date - start_date).days)
    order_date = start_date + timedelta(days=random_days)
    ship_date = order_date + timedelta(days=random.randint(0, 7))
    
    customer = random.choice(customers)
    shipping = random.choice(shipping_modes)
    
    # Each order has 1-5 items
    num_items = random.randint(1, 5)
    order_total = 0
    
    for item_idx in range(num_items):
        product = random.choice(products)
        quantity = random.randint(1, 10)
        discount_choices = [0, 0, 0, 0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
        discount = random.choice(discount_choices)
        
        sales = product["Unit Price"] * quantity * (1 - discount)
        # Profit varies: cost is roughly 50-80% of unit price
        cost = product["Unit Price"] * quantity * random.uniform(0.5, 0.8)
        profit = sales - cost
        
        order_total += sales
        
        order_details.append({
            "Order ID": f"ORD-{order_id:05d}",
            "Product ID": product["Product ID"],
            "Product Name": product["Product Name"],
            "Category": product["Category"],
            "Sub-Category": product["Sub-Category"],
            "Sales": round(sales, 2),
            "Quantity": quantity,
            "Discount": discount,
            "Profit": round(profit, 2)
        })
    
    orders.append({
        "Order ID": f"ORD-{order_id:05d}",
        "Order Date": order_date.strftime("%Y-%m-%d"),
        "Ship Date": ship_date.strftime("%Y-%m-%d"),
        "Shipping Mode": shipping,
        "Customer ID": customer["Customer ID"],
        "Customer Name": customer["Customer Name"],
        "Segment": customer["Segment"],
        "Region": customer["Region"],
        "State": customer["State"],
        "City": customer["City"]
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv("data/raw/superstore_orders.csv", index=False)
print(f"✅ Created {len(orders_df)} orders")

order_details_df = pd.DataFrame(order_details)
order_details_df.to_csv("data/raw/superstore_order_details.csv", index=False)
print(f"✅ Created {len(order_details_df)} order line items")

# Merge into full dataset
full_df = orders_df.merge(order_details_df, on="Order ID")
full_df.to_csv("data/raw/superstore_full.csv", index=False)
print(f"✅ Created merged dataset: {len(full_df)} rows")
print("✅ Superstore dataset generation complete!")