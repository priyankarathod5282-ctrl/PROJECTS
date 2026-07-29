class Employee:
    pass


class Manager(Employee):
    def display_info(self):
        print(self.emp_id)
        print(self.name)
        print(self.department)
        print(self.team_size)


m = Manager()

m.emp_id = 101
m.name = "Priya"
m.department = "IT"
m.team_size = 5

m.display_info()