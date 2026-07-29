# Tuples from the database: (emp_id, name, department, salary)
employee_1 = (101, "Alice Smith", "HR", 65000)
employee_2 = (102, "Bob Jones", "IT", 85000)

# 1. Unpack tuples directly into named variables
emp_id1, name1, dept1, salary1 = employee_1
emp_id2, name2, dept2, salary2 = employee_2

# 2. Print a formatted summary line for each employee
print(f"Employee {emp_id1}: {name1} works in {dept1} earning ${salary1:,}")
print(f"Employee {emp_id2}: {name2} works in {dept2} earning ${salary2:,}")