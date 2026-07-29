# Taking User Inputs
days_present = int(input("Enter number of days present: "))
total_working_days = int(input("Enter total working days: "))

# Calculation
percentage = (days_present / total_working_days) * 100

print("\n--- Attendance Report ---")
print("Attendance Percentage:", percentage, "%")

# Check bonus eligibility
if percentage >= 95:
    print("Eligible for Perfect Attendance Bonus!")
else:
    print("Not eligible for the bonus.")