raw_order_id = "  ord_9942 "
raw_customer = "   aNanya rEdDy  "
raw_item = "wireless mouse"
raw_price = " $1,499.00 "
raw_quantity = " 3 "
raw_tax_rate = "0.18"
clean_order_id=raw_order_id.strip().upper()
clean_customer = raw_customer.strip().title()
clean_item = raw_item.title()
clean_price=float(raw_price.strip().replace("$","").replace(",",""))
clean_quantity=int(raw_quantity)
clean_tax_rate =float(raw_tax_rate)
subtotal = clean_price * clean_quantity
tax_amount = subtotal * clean_tax_rate
grand_total = subtotal + tax_amount

print(f"Order: {clean_order_id}")
print(f"Customer: {clean_customer}")
print(f"Item: {clean_item} (x{clean_quantity})")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax (18%): ${tax_amount:.2f}")
print(f"Grand Total: ${grand_total:.2f}")
