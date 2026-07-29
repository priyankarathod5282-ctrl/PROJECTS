class Employee:
    def display_info(self):
        print(f"[{self.emp_id}] {self.name} - {self.department}")


# Create first employee
emp1 = Employee()
emp1.emp_id = "EMP101"
emp1.name = "P"
emp1.department = "Engineering"

# Create second employee
emp2 = Employee()
emp2.emp_id = "EMP102"
emp2.name = "Ask"
emp2.department = "Marketing"

# Display info for both
emp1.display_info()
emp2.display_info()