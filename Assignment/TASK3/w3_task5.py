# Sample 30-day attendance record (1 = present, 0 = absent)
attendance_record = [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]

# Count the number of days present
present_days = 0
for day in attendance_record:
    if day == 1:
        present_days += 1

# Calculate the attendance percentage
attendance_percentage = (present_days / 30) * 100

# Check conditions
if present_days == 30:
    print("Result: Perfect Attendance Award!")
elif attendance_percentage < 75:
    print(f"Result: Warning! Attendance is only {attendance_percentage:.1f}%")
else:
    print(f"Result: Normal attendance ({attendance_percentage:.1f}%)")