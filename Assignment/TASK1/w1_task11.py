exi_start = float(input("Existing Meeting Start Time (e.g., 9): "))
exi_end = float(input("Existing Meeting End Time (e.g., 11): "))
new_start = float(input("New Meeting Start Time: "))
new_end = float(input("New Meeting End Time: "))

# Checks if the new meeting overlaps with the existing one
if new_start < exi_end and new_end > exi_start:
    print("Result: Scheduling Conflict Detected!")
else:
    print("Result: Room Available (No Conflict)")