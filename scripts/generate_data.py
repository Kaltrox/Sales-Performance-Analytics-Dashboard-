import csv
import random
from datetime import datetime, timedelta
import os

# Set seed for reproducibility
random.seed(42)

# Ensure data directory exists
os.makedirs("data", exist_ok=True)
os.makedirs("dashboard", exist_ok=True)
os.makedirs("images", exist_ok=True)
os.makedirs("report", exist_ok=True)
os.makedirs("presentation", exist_ok=True)

# Data generation parameters
NUM_ENTRIES = 3000

CUSTOMER_NAMES = [
    "Alice Smith", "Bob Johnson", "Carol Williams", "David Brown", "Emma Jones",
    "Frank Miller", "Grace Davis", "Henry Wilson", "Irene Taylor", "Jack Anderson",
    "Karen Thomas", "Liam Jackson", "Mia White", "Noah Harris", "Olivia Martin",
    "Peter Thompson", "Quinn Garcia", "Rachel Martinez", "Sam Robinson", "Tina Clark",
    "Ulysses Rodriguez", "Victoria Lewis", "William Lee", "Xena Walker", "Yusuf Hall",
    "Zoe Allen", "Arthur Young", "Beatrice Hernandez", "Charles King", "Diana Wright",
    "Edward Scott", "Fiona Torres", "George Nguyen", "Hannah Hill", "Ian Flores",
    "Julia Green", "Kevin Adams", "Laura Nelson", "Michael Baker", "Nina Hall"
]

SEGMENTS = ["Consumer", "Corporate", "Home Office"]

REGIONAL_DATA = {
    "North": {
        "New York": ["New York City", "Buffalo", "Rochester"],
        "Illinois": ["Chicago", "Aurora", "Naperville"],
        "Massachusetts": ["Boston", "Worcester", "Cambridge"],
        "Pennsylvania": ["Philadelphia", "Pittsburgh", "Allentown"]
    },
    "South": {
        "Florida": ["Miami", "Orlando", "Tampa", "Jacksonville"],
        "Georgia": ["Atlanta", "Savannah", "Augusta"],
        "Texas": ["Houston", "Dallas", "Austin", "San Antonio"],
        "North Carolina": ["Charlotte", "Raleigh", "Greensboro"]
    },
    "East": {
        "Virginia": ["Virginia Beach", "Norfolk", "Richmond"],
        "Maryland": ["Baltimore", "Columbia", "Silver Spring"],
        "New Jersey": ["Newark", "Jersey City", "Paterson"],
        "Connecticut": ["Bridgeport", "New Haven", "Stamford"]
    },
    "West": {
        "California": ["Los Angeles", "San Francisco", "San Diego", "San Jose"],
        "Washington": ["Seattle", "Spokane", "Tacoma"],
        "Oregon": ["Portland", "Salem", "Eugene"],
        "Colorado": ["Denver", "Colorado Springs", "Aurora"]
    }
}

PRODUCTS_CATALOG = {
    "Furniture": {
        "Chairs": [
            ("Ergonomic Executive Office Chair", 250, 450, 0.15, 0.30),
            ("High-Back Mesh Desk Chair", 120, 220, 0.10, 0.25),
            ("Stackable Visitor Armchair", 60, 110, 0.05, 0.20),
            ("Gaming Recliner Leather Chair", 180, 320, 0.12, 0.28)
        ],
        "Tables": [
            ("Adjustable Height Standing Desk", 350, 650, 0.10, 0.25),
            ("Conference Table 8-Seater", 500, 950, -0.05, 0.20),
            ("Modern Wooden Coffee Table", 90, 160, 0.12, 0.22),
            ("Computer Workstation Desk", 200, 380, 0.08, 0.24)
        ],
        "Furnishings": [
            ("LED Desk Lamp with Wireless Charger", 30, 60, 0.20, 0.35),
            ("Floor Standing Mat & Cushion", 25, 45, 0.15, 0.30),
            ("Acoustic Desk Partition Screen", 70, 130, 0.10, 0.25)
        ]
    },
    "Technology": {
        "Laptop": [
            ("ProBook 15.6 Inch Core i7", 750, 1200, 0.12, 0.22),
            ("UltraSlim Touch 14 Inch Core i5", 550, 890, 0.15, 0.25),
            ("Workstation Beast 17 Inch Ryzen 9", 1100, 1850, 0.18, 0.28),
            ("Chromebook 11.6 Inch Enterprise", 180, 290, 0.08, 0.18)
        ],
        "Phone": [
            ("SmartPhone Pro Max 256GB", 600, 999, 0.20, 0.30),
            ("Business Flip Phone Dual SIM", 120, 210, 0.12, 0.22),
            ("VoIP Conference Phone System", 220, 390, 0.15, 0.25)
        ],
        "Accessories": [
            ("Wireless Ergonomic Mouse & Keyboard", 35, 75, 0.25, 0.40),
            ("USB-C Multi-Port Docking Station", 65, 130, 0.22, 0.38),
            ("Noise-Cancelling Bluetooth Headset", 80, 160, 0.20, 0.35),
            ("External SSD 1TB Portable", 70, 125, 0.18, 0.32)
        ]
    },
    "Office Supplies": {
        "Paper": [
            ("Multipurpose Copy Paper 20lb (5 Reams)", 15, 32, 0.20, 0.35),
            ("Heavyweight Photo Glossy Paper", 12, 25, 0.25, 0.40),
            ("Recycled Printer Paper Box", 20, 42, 0.18, 0.32)
        ],
        "Binders": [
            ("Heavy Duty 3-Ring Binder 2 Inch", 4, 9, 0.30, 0.45),
            ("Presentation Folder Pack of 25", 8, 18, 0.28, 0.42),
            ("Clear Sheet Protectors (100 Pack)", 6, 14, 0.25, 0.38)
        ],
        "Storage": [
            ("Plastic Stacking Storage Boxes (Set of 4)", 22, 48, 0.18, 0.32),
            ("Locking Metal File Cabinet 3-Drawer", 110, 195, 0.10, 0.22),
            ("Desktop File Organizer Tray", 12, 26, 0.22, 0.35)
        ],
        "Appliances": [
            ("Compact Countertop Coffee Maker", 45, 85, 0.15, 0.28),
            ("Heavy Duty Paper Shredder Cross-Cut", 65, 120, 0.12, 0.25),
            ("Mini Fridge 3.2 Cu Ft for Office", 110, 180, 0.08, 0.20)
        ],
        "Envelopes": [
            ("Self-Seal Security Envelopes #10 (500ct)", 10, 22, 0.30, 0.45),
            ("Padded Bubble Mailers 8.5x12 (50ct)", 14, 28, 0.25, 0.40)
        ],
        "Art": [
            ("Dry Erase Marker Set 12 Colors", 7, 15, 0.35, 0.50),
            ("Highlighter Chisel Tip Multi-Pack", 5, 11, 0.30, 0.45)
        ]
    }
}

PAYMENT_MODES = ["Cash", "Card", "UPI", "Online"]

start_date = datetime(2023, 1, 1)
end_date = datetime(2026, 6, 30)
days_span = (end_date - start_date).days

data_rows = []

customers = []
for i in range(1, 301):
    c_id = f"CUST-{1000 + i}"
    c_name = random.choice(CUSTOMER_NAMES)
    c_segment = random.choice(SEGMENTS)
    customers.append((c_id, c_name, c_segment))

for i in range(1, NUM_ENTRIES + 1):
    order_id = f"ORD-{random.randint(2023, 2026)}-{10000 + i}"
    random_days = random.randint(0, days_span)
    order_date = (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")
    
    cust_id, cust_name, segment = random.choice(customers)
    
    region = random.choice(list(REGIONAL_DATA.keys()))
    state = random.choice(list(REGIONAL_DATA[region].keys()))
    city = random.choice(REGIONAL_DATA[region][state])
    
    category = random.choice(list(PRODUCTS_CATALOG.keys()))
    sub_category = random.choice(list(PRODUCTS_CATALOG[category].keys()))
    prod_tuple = random.choice(PRODUCTS_CATALOG[category][sub_category])
    
    product_name, base_cost, base_price, min_margin, max_margin = prod_tuple
    
    quantity = random.choices([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], weights=[25, 25, 20, 10, 8, 4, 3, 2, 2, 1])[0]
    discount = random.choices([0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30], weights=[40, 20, 15, 10, 8, 4, 3])[0]
    
    unit_price = base_price * (1.0 + random.uniform(-0.05, 0.08))
    unit_cost = base_cost * (1.0 + random.uniform(-0.03, 0.05))
    
    gross_sales = unit_price * quantity
    total_sales = round(gross_sales * (1.0 - discount), 2)
    total_cost = unit_cost * quantity
    profit = round(total_sales - total_cost, 2)
    
    payment_mode = random.choice(PAYMENT_MODES)
    
    data_rows.append([
        order_id, order_date, cust_id, cust_name, segment,
        region, state, city, category, sub_category, product_name,
        quantity, total_sales, profit, discount, payment_mode
    ])

data_rows.sort(key=lambda x: x[1])

headers = [
    "Order_ID", "Order_Date", "Customer_ID", "Customer_Name", "Segment",
    "Region", "State", "City", "Category", "Sub_Category", "Product_Name",
    "Quantity", "Sales", "Profit", "Discount", "Payment_Mode"
]

output_file = os.path.join("data", "sales.csv")
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(data_rows)

print(f"Successfully generated {len(data_rows)} rows in '{output_file}'.")
