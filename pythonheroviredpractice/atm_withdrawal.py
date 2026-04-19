def atm_withdrawal(withdrawal_amount):

     current_balance=5000

     if withdrawal_amount <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        
        return False
     elif (withdrawal_amount%500) != 0:
        print("Error: Withdrawal amount must be multiple of 500")
        
        return False
     elif withdrawal_amount > current_balance:
        print(f"Error: Insufficient balance. Available: {current_balance}")
        
        return False
    
     remaining_balance=current_balance-withdrawal_amount

     print(f"Withdrawal successful. Amount: {withdrawal_amount}")
     print(f"Remaining balance: {remaining_balance}")
     
     return True
     

amount=float(input("Enter the amount:"))

print(f"Return : {atm_withdrawal(amount)} ")

# output
# Enter the amount:550
# Error: Withdrawal amount must be multiple of 500
# Return : False 


# Enter the amount:2500
# Withdrawal successful. Amount: 2500.0
# Remaining balance: 2500.0
# Return : True 