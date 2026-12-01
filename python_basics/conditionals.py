# Check a customer's order status
status = "shipped"

if status == "pending":
    print("Your order is being processed.")

elif status == "shipped":
    print("Your order is on its way.")

elif status == "delivered":
    print("Your order has arrived.")

else:
    print("Order status is unknown.")
