hours = float(input("Hours Worked: "))
rate = float(input("Hourly Rate: "))

if hours > 8:
    overtime_hours = hours - 8
    overtime_pay = overtime_hours * (rate * 1.5)
    print("Overtime Hours:", overtime_hours)
    print("Overtime Pay:", overtime_pay)
else:
    print("No Overtime worked.")