def atm_withdrawal():
    balance = 10000  # Initial balance ₹10,000
    
    print("Welcome to ATM")
    print("Your current balance is ₹", balance)
    
    while True:
        try:
            amount = input("\nEnter withdrawal amount (or type 'exit' to quit): ")
            
            if amount.lower() == 'exit':
                print("Thank you for using ATM. Goodbye!")
                break
            
            amount = float(amount)
            
            if amount <= 0:
                raise ValueError("Withdrawal amount must be greater than zero.")
            
            if amount > balance:
                raise ValueError("Insufficient balance.")
            
            balance -= amount
            print("Withdrawal successful!")
            print("Remaining balance is ₹", balance)
        
        except ValueError as e:
            print("Error:", e)
        
        except Exception:
            print("Invalid input! Please enter a valid number.")


atm_withdrawal()
