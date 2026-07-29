class Employee:
    company_name = "Digital Dream Institute"


# Create first employee object
emp1 = Employee()
emp1.emp_id = "EMP101"
emp1.name = "Priyanka"

# Create second employee object
emp2 = Employee()
emp2.emp_id = "EMP102"
emp2.name = "RRK"

# Display details along with the shared company name
print(f"{emp1.name} works at {emp1.company_name}")
print(f"{emp2.name} works at {emp2.company_name}")

# You can also access it directly from the class
print(f"Company Name: {Employee.company_name}")