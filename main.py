name = str(input("Enter a customer name: "))
product_name = str(input("Enter a product name: "))
price_per_unit = int(input("Enter price per unit(KZT): "))
quantity = int(input("Enter a quantity: "))

subtotal = price_per_unit * quantity
if(subtotal > 5000):
    discount = 0.1 * subtotal
else:
    discount = 0
total = subtotal - discount

print("=" * 30)
print("         SHOP RECEIPT")
print("=" * 30)
print("Customer: " + name )
print("Product: " + product_name)
print("Price: " + str(float((price_per_unit))))
print("Quantity: " + str(quantity))
print("-" * 30)
print("Subtotal: " + str(float((subtotal))))
print("Discount: " + str(float((discount))))
print("Total: " + str(float((total))))
print("=" * 30)

print("Discount applied: ", subtotal > 5000)
print("Paid more than 3000: ", total > 3000)