raw_orders = [
    {"id": "ORD-101", "customer": "  ananya ", "amount": "$1,250.00", "status": "paid"},
    {"id": "ORD-102", "customer": "RAHUL", "amount": "$320.00", "status": "refunded"},
    {"id": "ORD-103", "customer": " meera ", "amount": "$2,100.50"},
    {"id": "ORD-104", "customer": "vikram", "amount": "-50.00", "status": "paid"},
    {"id": "ORD-105", "customer": "  priya", "amount": "$450.00", "status": "paid"},
]
total_revenue = 0.0
valid_orders = 0
vip_orders = 0
skipped_orders = 0

for order in raw_orders:
    customer = order["customer"].strip().title()
    amount = float(order["amount"].strip().replace("$", "").replace(",", ""))
    status = order.get("status", "unknown")

    if amount <= 0 or status != "paid":
        print(f"SKIPPED | {order['id']} | {customer} | status={status} | {amount:.2f}")
        skipped_orders += 1
    elif amount >= 1000:
        print(f"vip  | {order['id']} | {customer} | status={status} | ${amount:.2f}")
        vip_orders+=1
        valid_orders+=1
        total_revenue+=amount
    else:
        print(f"ordinary | {order['id']} | {customer} | status={status} | ${amount:.2f}")
        valid_orders+=1
        total_revenue+=amount
print(f"total_revenue:{total_revenue} | valid_orders :{valid_orders} | vip_orders :{vip_orders} | skipped_orders:{skipped_orders}")
                            
