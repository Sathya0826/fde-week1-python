raw_orders = [" $1,250.00 ", " -45.50", " $320.00 ", "0", " $2,100.50 ", " $89.99 "]
#clean_order=float(raw_orders.replace("$","").replace(",",""))
#print(clean_order)

total_revenue = 0.0
valid_orders = 0
vip_orders = 0
skipped_orders = 0
for value  in raw_orders:
    price = float(value.strip().replace("$","").replace(",",""))
    if price<=0:
        print(f" skipped invalid order : {price}")
        skipped_orders=skipped_orders + 1 
    elif price>=1000:
        print(f"vip order :{price:.2f}")
        vip_orders=vip_orders+1
        valid_orders=valid_orders+1
        total_revenue=total_revenue+price

    else:
        print(f"standard order : {price:.2f}")
        valid_orders=valid_orders+1
        total_revenue=total_revenue+price


print(f"total_revenue :{total_revenue} , vip_orders:{vip_orders} , skipped_orders : {skipped_orders} , valid_orders : {valid_orders}")

