from employee import Employee # importing class from module

# Create 2 employee objects
e1 = Employee()
e1.name = "Rahul"           # assign attributes using dot notation
e1.emp_id = "DEP104"
e1.department = "IT"

e2 = Employee()
e2.name = "Priya"
e2.emp_id = "HR105"
e2.department = "HR"

# Display details
print("----- EMPLOYEE 1 -----")
e1.display_info()

print("----- EMPLOYEE 2 -----")
e2.display_info()