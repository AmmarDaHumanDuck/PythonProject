import time

ans = 0

summary = []
accounts = {1234: ["Alpha", 1000], 2345: ["Beta", 2000],
            3456: ["Gamma", 3000], 6789: ["Delta", 4000]}

attempt_count = 0

print("\nWelcome to the Python ATM!\n")
pin = int(input("Please enter your 4 digit pin number: "))

while pin not in accounts:
    pin = int(input("\nWrong pin, try again!\n\nEnter your 4 digit pin again: "))
    attempt_count += 1
    if attempt_count == 2:
        print("\nAccess Denied\n")
        break
       
bal = accounts[pin][1]
user = accounts[pin][0]

if pin in accounts:
        print("\nAccess Granted! Welcome " + str(user))
        while pin in accounts:
            ans = int(input("\nPlease choose from 1-5 \n 1. Balance \n 2. Deposit \n 3. Withdraw \n 4. Transfer Money \n 5. View Transaction History\n 6. Exit \n\nChoice: "))

            if ans == 1:
                print("Your balance is $" + str(bal))
            elif ans == 2:
                deposit = float(input("How much would you like to deposit? "))
                newbal = bal + deposit 
                print("Your new balance is: $" + str(newbal))
                bal = newbal
                summary.append("Deposited $" + str(deposit) )
            elif ans == 3:
                    withdraw = float(input("How much would you like to withdraw? "))
                    while withdraw > bal:
                        print("Sorry! please enter an amount less than $" + str(bal))
                        withdraw = float(input("How much would you like to withdraw? "))
                    if withdraw <= bal: 
                        newbal = bal - withdraw 
                        print("Your new balance is: $" + str(newbal))
                        bal = newbal
                        summary.append("Withdrew $" + str(withdraw) )

                    else:
                        newbal = bal - withdraw 
                        print("Your new balance is: $" + str(newbal))
                        bal = newbal
                        summary.append("Withdrew $" + str(withdraw) )
                        
            elif ans == 5:
                if len(summary) == 0:
                    print("You have no transactions yet!")
                else:
                    print ("\n" + str(user) + "'s transaction history is:\n ")
                    print("Your final balance is $" + str(bal))
                for x in summary: 
                    print(x)
                    
            elif ans == 4:
                payee = input("Who would you like to transfer money to? ")
                transfer = float(input("How much would you like to transfer? "))
                while transfer > bal:
                    print("Sorry! please enter an amount less than $" + str(bal))
                    transfer = float(input("How much would you like to transfer? "))
                if transfer <= bal: 
                    newbal = bal - transfer 
                    print("Your new balance is: $" + str(newbal))
                    bal = newbal
                    summary.append("Transferred $" + str(transfer) + " to " + payee)

                else:
                    newbal = bal - transfer 
                    print("Your new balance is: $" + str(newbal))
                    bal = newbal
                    summary.append("Transferred $" + str(transfer) + " to " + payee)
                                    
            elif ans == 6:
                for second in range (3,0,-1):
                    print(second)
                    time.sleep(0.5)
                print("Thank you for using the Python ATM!")
                break
                               
            else:
                 print("Sorry! please select a number from 1 to 5")
