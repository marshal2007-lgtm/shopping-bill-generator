print("===================================")
print("       SHOPPING BILL GENERATOR")
print("===================================")

customer = input("Enter Customer Name: ")

items = []
total = 0

while True:
    product = input("\nEnter Product Name: ")
    price = float(input("Enter Product Price: ₹"))
    quantity = int(input("Enter Quantity: "))

    amount = price * quantity
    total += amount

    items.append([product, price, quantity, amount])

    choice = input("\nAdd another product? (yes/no): ")

    if choice.lower() != "yes":
        break

discount = total * 0.10
gst = (total - discount) * 0.05
final_total = total - discount + gst

print("\n")
print("===================================")
print("          SHOPPING RECEIPT")
print("===================================")

print("Customer Name:", customer)

print("-----------------------------------")
print("Product      Qty    Price   Amount")
print("-----------------------------------")

for item in items:
    print(f"{item[0]:<12} {item[2]:<6} ₹{item[1]:<7.2f} ₹{item[3]:.2f}")

print("-----------------------------------")
print(f"Subtotal:       ₹{total:.2f}")
print(f"Discount (10%): ₹{discount:.2f}")
print(f"GST (5%):       ₹{gst:.2f}")
print("-----------------------------------")
print(f"FINAL TOTAL:    ₹{final_total:.2f}")
print("===================================")
print("       THANK YOU! VISIT AGAIN")
print("===================================")