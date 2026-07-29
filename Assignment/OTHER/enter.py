def loan_eligibility(credit,salary):
    if credit >= 720:
        if salary >= 30000:
            print("Eligible for loan")
        else:
            print("Not eligible for loan")
    else:
        print("Not eligible for loan")
loan_eligibility(750, 35000)