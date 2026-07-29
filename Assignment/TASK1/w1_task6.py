price = float(input("Product Price: "))
discount = float(input("Discount %: "))
tax = float(input("Tax %: "))

discounted_price = price - (price * discount / 100)
final_price = discounted_price + (discounted_price * tax / 100)

print("Final Price:", final_price)