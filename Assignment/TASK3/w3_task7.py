def check_bonus(years_of_experience, performance_rating):
    # Conditional check
    if years_of_experience > 2 and performance_rating >= 8:
        return "Eligible"
    else:
        return "Not Eligible"

# Call function for 3 different employees
emp1 = check_bonus(3, 9)   # 3 years, rating 9
emp2 = check_bonus(1, 8)   # 1 year, rating 8  
emp3 = check_bonus(5, 7)   # 5 years, rating 7

print("Employee 1: ", emp1)
print("Employee 2: ", emp2)
print("Employee 3: ", emp3)