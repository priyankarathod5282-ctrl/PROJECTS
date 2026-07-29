# Taking User Inputs
current_stock = int(input("Enter current stock: "))
min_threshold = int(input("Enter minimum threshold: "))
max_capacity = int(input("Enter maximum capacity: "))

# Stock status check
print("\n--- Stock Status Report ---")
if current_stock < min_threshold:
    print("Stock Status: Low")
elif current_stock > max_capacity:
    print("Stock Status: Overstocked")
else:
    print("Stock Status: Optimal")