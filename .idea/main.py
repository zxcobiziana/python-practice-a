customer = input("Enter customer name: ")
product = input("Enter product name: ")
price = float(input("Enter price per unit (KZT): "))
quantity = int(input("Enter quantity: "))

subtotal = price * quantity
discount = subtotal * 0.1 if subtotal > 5000 else 0
total = subtotal - discount

print("=" * 30)
print("         SHOP RECEIPT         ")
print("=" * 30)
print("Customer :", customer)
print("Product  :", product)
print("Price    :", price, "KZT")
print("Quantity :", quantity)
print("-" * 30)
print("Subtotal :", subtotal, "KZT")
print("Discount :", discount, "KZT")
print("Total    :", total, "KZT")
print("=" * 30)

print("Discount applied:", subtotal > 5000)
print("Paid more than 3000:", total > 3000)
