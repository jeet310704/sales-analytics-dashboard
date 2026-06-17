import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

random.seed(42)
np.random.seed(42)

PRODUCTS = {
    "Technology": ["Laptop", "Monitor", "Keyboard", "Mouse", "Webcam", "Headset", "USB Hub", "Printer", "Scanner", "Tablet"],
    "Furniture": ["Office Chair", "Standing Desk", "Bookshelf", "Filing Cabinet", "Whiteboard", "Monitor Stand", "Desk Lamp", "Couch", "Coffee Table", "Storage Rack"],
    "Office Supplies": ["Pen Set", "Notebook", "Stapler", "Paper Ream", "Binder", "Highlighters", "Sticky Notes", "Tape Dispenser", "Scissors", "Folder Pack"],
}

COST_RANGE = {
    "Laptop": (600, 1100), "Monitor": (150, 400), "Keyboard": (20, 90),
    "Mouse": (10, 60), "Webcam": (30, 120), "Headset": (25, 150),
    "USB Hub": (10, 45), "Printer": (80, 300), "Scanner": (50, 200), "Tablet": (200, 700),
    "Office Chair": (120, 400), "Standing Desk": (250, 800), "Bookshelf": (60, 200),
    "Filing Cabinet": (80, 250), "Whiteboard": (40, 180), "Monitor Stand": (20, 80),
    "Desk Lamp": (15, 60), "Couch": (300, 900), "Coffee Table": (80, 300), "Storage Rack": (40, 150),
    "Pen Set": (3, 15), "Notebook": (4, 20), "Stapler": (5, 25), "Paper Ream": (4, 12),
    "Binder": (3, 10), "Highlighters": (2, 10), "Sticky Notes": (2, 8),
    "Tape Dispenser": (3, 12), "Scissors": (3, 15), "Folder Pack": (5, 18),
}

MARGIN = {
    "Technology": (0.12, 0.28),
    "Furniture": (0.18, 0.38),
    "Office Supplies": (0.20, 0.45),
}

SEGMENTS = ["Consumer", "Corporate", "Home Office", "Small Business"]
SEGMENT_WEIGHTS = [0.40, 0.30, 0.15, 0.15]

CITIES_STATES = [
    ("New York", "New York"), ("Los Angeles", "California"), ("Chicago", "Illinois"),
    ("Houston", "Texas"), ("Phoenix", "Arizona"), ("Philadelphia", "Pennsylvania"),
    ("San Antonio", "Texas"), ("San Diego", "California"), ("Dallas", "Texas"),
    ("San Jose", "California"), ("Austin", "Texas"), ("Jacksonville", "Florida"),
    ("Fort Worth", "Texas"), ("Columbus", "Ohio"), ("Charlotte", "North Carolina"),
    ("Indianapolis", "Indiana"), ("San Francisco", "California"), ("Seattle", "Washington"),
    ("Denver", "Colorado"), ("Nashville", "Tennessee"), ("Boston", "Massachusetts"),
    ("Las Vegas", "Nevada"), ("Portland", "Oregon"), ("Atlanta", "Georgia"),
    ("Miami", "Florida"), ("Minneapolis", "Minnesota"), ("Tucson", "Arizona"),
    ("Fresno", "California"), ("Sacramento", "California"), ("Kansas City", "Missouri"),
]

CITY_WEIGHTS = [
    0.08, 0.07, 0.06, 0.06, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04,
    0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03,
    0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02,
]

START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

def random_date():
    delta = END_DATE - START_DATE
    return START_DATE + timedelta(days=random.randint(0, delta.days))

def generate_dataset(n=500):
    rows = []
    for i in range(1, n + 1):
        order_id = f"ORD-{i:05d}"
        order_date = random_date().strftime("%Y-%m-%d")
        customer_id = f"CUST-{random.randint(1000, 4999):04d}"
        segment = random.choices(SEGMENTS, weights=SEGMENT_WEIGHTS)[0]
        category = random.choices(list(PRODUCTS.keys()), weights=[0.35, 0.30, 0.35])[0]
        product = random.choice(PRODUCTS[category])
        city, state = random.choices(CITIES_STATES, weights=CITY_WEIGHTS)[0]

        cost_low, cost_high = COST_RANGE[product]
        unit_cost = round(random.uniform(cost_low, cost_high), 2)
        margin_low, margin_high = MARGIN[category]
        margin = random.uniform(margin_low, margin_high)
        unit_price = round(unit_cost * (1 + margin), 2)

        quantity = random.choices([1, 2, 3, 4, 5, 6, 8, 10], weights=[35, 25, 15, 10, 6, 4, 3, 2])[0]

        revenue = round(unit_price * quantity, 2)
        cost = round(unit_cost * quantity, 2)
        profit = round(revenue - cost, 2)

        rows.append({
            "Order ID": order_id,
            "Order Date": order_date,
            "Customer ID": customer_id,
            "Customer Segment": segment,
            "Product": product,
            "Category": category,
            "City": city,
            "State": state,
            "Quantity": quantity,
            "Revenue": revenue,
            "Cost": cost,
            "Profit": profit,
        })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = generate_dataset(500)
    out_path = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "sales_data_raw.csv")
    out_path = os.path.normpath(out_path)
    df.to_csv(out_path, index=False)
    print(f"Dataset saved to: {out_path}")
    print(f"Shape: {df.shape}")
    print(f"\nSample (first 5 rows):\n{df.head().to_string()}")
    print(f"\nRevenue range: ${df['Revenue'].min():,.2f} — ${df['Revenue'].max():,.2f}")
    print(f"Profit range:  ${df['Profit'].min():,.2f} — ${df['Profit'].max():,.2f}")
    print(f"Categories:    {df['Category'].value_counts().to_dict()}")
    print(f"Segments:      {df['Customer Segment'].value_counts().to_dict()}")
