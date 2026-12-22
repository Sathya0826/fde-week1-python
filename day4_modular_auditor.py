raw_orders = [
    {"id": "ORD-101", "customer": "  ananya ", "amount": "$1,250.00", "status": "paid"},
    {"id": "ORD-102", "customer": "RAHUL", "amount": "$320.00", "status": "refunded"},
    {"id": "ORD-103", "customer": " meera ", "amount": "$2,100.50"},
    {"id": "ORD-104", "customer": "vikram", "amount": "-50.00", "status": "paid"},
    {"id": "ORD-105", "customer": "  priya", "amount": "$450.00", "status": "paid"},
]
def clean_name(raw_name):
    cleaned=(raw_name.strip().title())
    return cleaned
def clean_price(raw_price):
    cleaned=float(raw_price.strip().replace("$","").replace(",",""))
    return cleaned
def classify_order(amount, status):
    if amount <= 0 or status != "paid":
        return "SKIPPED"
    elif amount >= 1000:
        return "VIP"
    else:
        return "Standard"
total_revenue = 0.0
valid_orders = 0
vip_orders = 0
skipped_orders = 0
for order in raw_orders:
    customer = clean_name(order["customer"])
    amount = clean_price(order["amount"])
    status = order.get("status", "unknown")
    tier = classify_order(amount, status)
    if amount <= 0 or status != "paid":
        print(f"skipped order")
        skipped_orders+=1
    elif amount>=1000:
        print(f"vip_order :${amount:.2f}")
        vip_orders+=1
        valid_orders+=1
        total_revenue+=amount
    else:
        print(f"valid_order:${amount:.2f}")
        valid_orders+=1
        total_revenue+=amount
print(f"Total Revenue: ${total_revenue:.2f} | Valid: {valid_orders} | VIP: {vip_orders} | Skipped: {skipped_orders}")

