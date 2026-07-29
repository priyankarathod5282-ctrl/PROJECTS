def generate_emp_id(dept_code, number):
    return f"{dept_code}-{number:}"

def is_eligible_for_bonus(years, rating):
    return years >= 2 and rating >= 5

def calculate_attendance_percent(present_days, total_days):
    return (present_days / total_days) * 100