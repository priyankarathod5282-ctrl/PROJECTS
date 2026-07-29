def calculate_total(*item_prices):
    return sum(item_prices)
x=calculate_total([199, 349, 899])
y=calculate_total([499])
print(x,y)
