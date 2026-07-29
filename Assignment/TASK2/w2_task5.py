# 12 months of revenue data
revenue = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]

# Slice first quarter (months 1-3 -> indices 0 to 3)
q1 = revenue[0:3]

# Slice last quarter (months 10-12 -> indices 9 to 12)
q4 = revenue[9:12]

# Concatenate both quarters
peak_season = q1 + q4
print("Peak Season List:", peak_season)