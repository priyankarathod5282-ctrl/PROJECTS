exp = float(input("Years of Experience: "))
rating = float(input("Performance Rating: "))

if exp > 2 and rating >= 8:
    print("Eligible for Bonus")
else:
    print("Not Eligible")