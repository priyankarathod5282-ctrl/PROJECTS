def calculate_total(sales):
    total = sum(sales)
    average = total / len(sales)
    return total, average

sales = [100, 200, 150, 300, 250, 400, 350]

total, average = calculate_total(sales)

print("Total:", total)
print("Average:", average)