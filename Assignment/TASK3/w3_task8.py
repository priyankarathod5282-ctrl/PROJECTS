# List of tuples: (room_name, start_time, end_time)
bookings = [
    ("Room A", "09:00 AM", "10:00 AM"),
    ("Room B", "10:30 AM", "11:30 AM"),
    ("Room A", "02:00 PM", "03:00 PM"),
    ("Room C", "04:00 PM", "05:00 PM")
]

print("----- MEETING SCHEDULE FOR TODAY -----")

# Loop through the list of tuples
for booking in bookings:
    room = booking[0]
    start = booking[1]
    end = booking[2]

    print(f"{room} : {start} to {end}")