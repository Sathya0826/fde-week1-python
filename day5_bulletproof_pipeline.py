raw_orders = [
    {"id": "ORD-301", "customer": "  ananya ", "amount": "$1,500.00", "status": "paid"},
    {"id": "ORD-302", "customer": "rahul", "amount": "N/A", "status": "paid"},
    {"id": "ORD-303", "customer": None, "amount": "$600.00", "status": "paid"},
    {"id": "ORD-304", "customer": "vikram", "amount": "-75.00", "status": "paid"},
    {"id": "ORD-305", "customer": " meera ", "amount": "$950.00"},
    {"id": "ORD-306", "customer": "  priya ", "amount": None, "status": "paid"},
    {"id": "ORD-307", "customer": "  kiran ", "amount": "$420.50", "status": "paid"},
]

def safe_clean_name(raw_name):
    try:
        return raw_name.strip().title()
    except AttributeError:
        return "Unknown Customer"

def safe_clean_price(raw_price):
    try:
        return float(raw_price.strip().replace("$", "").replace(",", ""))
    except (ValueError, TypeError, AttributeError):
        return None

def classify_order(amount, status):
    if amount is None:
        return "CORRUPT"
    elif amount <= 0 or status != "paid":
        return "SKIPPED"
    elif amount >= 1000:
        return "VIP"
    else:
        return "Standard"

total_revenue = 0.0
valid_orders = 0
vip_orders = 0
skipped_orders = 0
corrupt_orders = 0

for order in raw_orders:
    customer = safe_clean_name(order.get("customer"))
    amount = safe_clean_price(order.get("amount"))
    status = order.get("status", "unknown")
    tier = classify_order(amount, status)

    if tier == "CORRUPT":
        print(f"CORRUPT | {order['id']} | {customer}")
        corrupt_orders += 1
    elif tier == "SKIPPED":
        print(f"SKIPPED | {order['id']} | {customer} | status={status}")
        skipped_orders += 1
    elif tier == "VIP":
        print(f"VIP | {order['id']} | {customer} | ${amount:.2f}")
        vip_orders += 1
        valid_orders += 1
        total_revenue += amount
    else:
        print(f"Standard | {order['id']} | {customer} | ${amount:.2f}")
        valid_orders += 1
        total_revenue += amount

print(f"Total Revenue: ${total_revenue:.2f} | Valid: {valid_orders} | VIP: {vip_orders} | Skipped: {skipped_orders} | Corrupt: {corrupt_orders}")
