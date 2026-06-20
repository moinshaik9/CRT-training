#problem statement
#simulate the atm machinesystem
#1. correct pin is required
#2.withdraw only if balance is sufficient which is 5000 rs

'''pin check
balance check
withdraw the amount'''
pin = int(input("enter pin: "))
if pin == 1234:
    amount = float(input("enter the amount: "))
    if amount <= 5000:
        print("withdrawal successful")
    else:
        print("insufficient balance")
else:
    print("incorrect pin")
    
