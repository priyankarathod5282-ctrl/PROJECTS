sales = [450, 120, 890, 310, 560]

# Sort in ascending order
sales.sort()
print("Ascending Order:", sales)

# Display in descending order using reverse() without modifying the list permanently
# (Creating a copy first so the original sorted order stays intact)
sales_copy = sales.copy()
sales_copy.reverse()
print("Descending Order:", sales_copy)