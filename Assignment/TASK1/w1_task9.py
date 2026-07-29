requested = float(input("Requested Budget: "))
allocated = float(input("Allocated Budget: "))
score = float(input("Department Performance Score: "))

if requested <= allocated and score >= 7:
    print("Budget Status: Approved")
else:
    print("Budget Status: Denied")