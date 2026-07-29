product_codes = ["A101", "B202", "A101", "C303", "A101", "D404"]

search_code = "A101"

# Count occurrences and find first position
count = product_codes.count(search_code)
first_index = product_codes.index(search_code)

print("Product Code", search_code, "appears", count, "times.")
print("First occurrence is at index position:", first_index)