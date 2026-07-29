#class phone:
   # def make_call(self):
  #      print("Making a phone call")
 #   def play_game(self):
      #   print("Playing a game")
#p1=phone()
#p1.make_call()
#p1.play_game()

#class phone:
   # def set_color(self,color):
    #    self.color=color
    #def set_cost(self,cost):
     #   self.cost=cost
    #def show_color(self):
     #   return self.color
    #def show_cost(self):
     #   return self.cost
    #def make_call(self):
     #   print("Making a phone call")
    #def play_game(self):
     #       print("Playing a game")
#p1=phone()
#p1.make_call()
#p1.play_game()
#p1.set_color("Black")
#p1.set_cost(1000)
#print(p1.show_color())
#print(p1.show_cost())


def total_cost(first_time, amount):
    if first_time and amount > 12000:
        print("25% discount applied")
        discount=amount * (25/100)
        return amount-discount
    elif first_time and amount <= 12000:
        print("5% discount applied")
        discount=amount * (5/100)
        return amount-discount
    else:
        print("No discount applied becausee u r old customer")
        return amount


# Take input from user
first_time_input = input("Is this your first purchase? (yes/no): ").lower()
amount = float(input("Enter purchase amount: "))

# Convert input to boolean
if first_time_input == "yes":
    first_time = True
else:
    first_time = False
# Print result
print("Total cost =", total_cost(first_time, amount))
