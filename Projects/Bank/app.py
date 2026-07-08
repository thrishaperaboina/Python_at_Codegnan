## user table
users = {
    1234: {'name':'Thrisha','Email':"peraboinathrisha@gmail.com",'balance':10000,'password':'12345'},
    1235: {'name':'Thrisha','Email':"thrishaperaboina16@gmail.com",'balance':10000,'password':'12435'}
         }
## services
def register(name:str,email:str,initial_deposit:int,password:str):
    pass
def login(account:int,password:str)->bool:
    if account in users and users[account]['password'] == password:
        return True
    else:
        return False
    
## balance function definition
def balance(account:int)-> int:
    curr_amount=users[account]['balance']   
    return curr_amount


## withdraw function definition
def withdraw(account:int,withdraw_amount:int)->str:
    if withdraw_amount>users[account]['balance']:
        return "Insufficient balance"
    else:
        users[account]['balance']-=withdraw_amount
        return f"Withdraw amount: {withdraw_amount}"
1
## deposit function definition
def deposit(account:int,deposit_amount:int)->int:
    users[account]['balance']+=deposit_amount
    return users[account]['balance']    

## Transfer function definition
def transfer(sender:int,reciever:int,transfer_amount:int)->int:
    if transfer_amount>users[sender]['balance']:
        return "Insufficient balance"
    else:
        users[sender]['balance']-=transfer_amount
        users[reciever]['balance']+=transfer_amount
        return users[sender]['balance']
## Ministatement functiuon definition
def Ministatement(account:int)->int:
    return users[account]
## logout function definition
def logout():
    print("You have been logged out.")

## main
if __name__ == "__main__":

    print("welcome to the small scale bank")
    print("1.Register \n 2.login")
    choice =int(input("Select your choice:"))

    ## calling register function
    if choice==1:
        print("Registeration page under development process")

    ## calling login function
    elif choice==2:
        account=int(input("Enter your account number:"))
        password=input("enter your password:")
        login_val=login(account=account,password=password)
        while login_val:
            print("The small scale bank providing services:")
            print("1.Balance \n 2.Withdraw \n 3.Deposit \n 4.Transfer \n 5.Ministatement \n 6.Logout")
            choice = int(input("Select a service(1-6):"))  

            if choice ==1:
                ##call balance function
                current_balance=balance(account=account)
                print(f"Your current balance is:{current_balance}")
            elif choice==2:
                amount=int(input("Enter your with draw amount:"))
                ## call withdraw function
                res=withdraw(account=account,withdraw_amount=amount)
                print(res)
            elif choice==3:
                amount=int(input("Enter your deposit amount:"))
                ## call deposit function
                current_balance=deposit(account=account,deposit_amount=amount)
                print(f"Your current balance is:{current_balance}")
            elif choice==4:
                reciever_account=int(input("Enter the reciever account number:"))
                transfer_amount=int(input("Enter your transfer amount:"))
                ## call transfer function
                current_balance=transfer(sender=account,reciever=reciever_account,transfer_amount=transfer_amount)
                print(f"Your current balance is:{current_balance}")
            elif choice==5:
                ## call ministatement function
                res=Ministatement(account=account)
                print(res)  
            elif choice==6:
                ## call logout function
                logout()
                break
            else:
                print("Invalid choice. Please select a valid service.")
    else:
        print("Thankyou!!!")
            
                
                
                



