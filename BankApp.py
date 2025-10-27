# OOP PRACTICAL (BANK APP SYSTEM)
#a. user registration :
#    Customer requirements: 
#      firstname, lastname, email, phone, NIN, home_address, 
#      gender, occupation, state_of_origin, LGA, DOB  
#    staff's requirements:
#        firstname, lastname, email, phone, gender
#b. Deposit
#c. Withdraw
#d. check blance
#e. Transfer operation
#f. update user account details
#g. view user details
#h. restrict user account
#i. delete bank account

# system users
#1. customer
#2. staff
#3. manager




customers=[]
staff=[]
manager={"username" : "manager", "password" : "1234567"}
# define user class
class User:
    def __init__(self, firstname, lastname, email, phone, gender):
        self.firstname=firstname
        self.lastname=lastname
        self.email=email
        self.phone=phone
        self.gender=gender

#customer class        
class Customer(User):
    def __init__(self, firstname, lastname, email, phone, 
            gender, NIN, home_address, occupation, 
            state_of_origin, LGA, DOB ):
        super().__init__(firstname, lastname, email, phone, gender )
        self.NIN=NIN
        self.home_address=home_address
        self.occupation = occupation
        self.state_of_origin = state_of_origin
        self.LGA=LGA
        self.DOB=DOB

    # method to handle customer registration    
    def registerCustomer(self, account_number):
        new_customer={
            "firstname" : self.firstname,
            "lastname" : self.lastname,
            "email" : self.email,
            "phone" : self.phone,
            "gender" : self.gender,
            "NIN" : self.NIN,
            "home_address" : self.home_address,
            "occupation" : self.occupation,
            "state_of_origin" : self.state_of_origin,
            "LGA" : self.LGA,
            "DOB" : self.DOB,
            "account_number" : account_number, 
            "balance" : 0.00,
            "restricted" : False
        }  
        customers.append(new_customer)
        print(f"Registration was successful. Your account number is: {account_number}")  

    # method to handle deposit
    def depositMoney(self, account_number, amount):
        for customer in customers:
            if customer["account_number"]==account_number:
                new_bal=customer["balance"]+amount
                customer["balance"]=new_bal
                print("Deposit was successful.")
            else: 
                pass

    # method to handle withdrawal  
    def withdrawMoney(self, account_number, amount):
        for customer in customers:
            if customer["account_number"]==account_number:
                if customer["restricted"]!=True:
                    if customer["balance"]>amount:
                        new_bal=customer["balance"]-amount
                        print(f"{amount} withdrawn from {customer["firstname"]} account")
                        customer["balance"]=new_bal
                else:
                    print("insufficient funds!")  
            else:
                print("Access denied, Kindly contact customer service") 
        else:
            pass         

    # method to handle check balance
    def checkBalance(self, account_number):
        for customer in customers:
            if customer["account_number"]==account_number:
                if customer["restricted"]!=True:
                    print(f"{customer["firstname"]} {customer["lastname"]} balance is: {customer["balance"]}")
            else:
                print("Access denied, Kindly contact customer service")
        else: 
            pass        

    # method to handle transfer operation
    def transferMoney(self, sender_account, receiver_account, amount):
        for customer in customers:
            if customer["account_number"] == sender_account:
                if customer["restricted"] != True:
                    if customer["balance"] >= amount:
                        print("Insufficient funds!")
                        return
                    else:
                        for receiver_customer in customers:
                            if receiver_customer["account_number"] == receiver_account:
                                receiver_customer["balance"] += amount
                                customer["balance"] -= amount
                                print(f"{amount} has been successfully transfered to {receiver_customer['firstname']}")
                else:
                    print("Access denied, Kindly contact customer service")


    # method to handle update user account details
    def updateDetails(self, *details):
        for customer in customers:
             if customer["account_number"]==item["account_number"]:
                for item in details:
                    if item["email"] and ["phone"]:
                        customer["email"]=item["email"]
                        customer["phone"]=item["phone"]
                        print("customer's details submitted")
                    elif item["email"]!=None and item["phone"]==None: 
                        customer["phone"]=item["phone"]
                        print("New phone has submitted for changes")
                    elif item["email"]!=None and item["phone"]==None: 
                        customer["email"]=item["email"]  
                        print("New email address has been submitted for changes") 

    # method to handle view user details operation
    def viewUserDetails(self, account_number):
        for customer in customers:
            if customer["account_number"]==account_number:
                print(f"""First name: {customer['firstname']}, Last name: {customer['lastname']},
                        Account Number: {customer['account_number']},
                        Email Address: {customer['email']},
                        Phone Number: {customer['phone_number']},
                        State of Origin: {customer['state_of_origin']},
                        LGA: {customer['lga']},
                        Date of Birth: {customer['dob']},
                        Account balance: {customer['balance']},
                        NIN: {customer['nin']},
                        Occupation: {customer['occupation']},
                        Gender: {customer['gender']},
                        Home address: {customer['home_address']}""")
            elif customer["account_number"]!=account_number and customer==customers[-1]:
                print("Invalid account number....")

    # method to handle account restriction
    def accountRestriction(self, account_number):
        for customer in customers:
           if customer["account_number"]==account_number:
               customer["restricted"]==True
               return print(f"{customer["firstname"]} account has been restricted.")
           elif customer["account_number"] != account_number and customer == customers[-1]:
               return print("No account found. kindly check the account number providded.")
           else:
               pass

    # method to handle delete account operation
    def deleteCustomer(self, account_number):
        for customer in customers:
           if customer["account_number"]==account_number:
               customers.remove(customers)
               return print(f"{customer["firstname"]} account has been Deleted from the list.")
           elif customer["account_number"] != account_number and customer == customers[-1]:
               return print("No account found. kindly check the account number providded.")
           else:
               pass
           


#staff class
class Staff(User):
    def __init__(self):
        pass
        #self.staffList[]

    # method to handle staff registration 
    def addStaff(self, staff_name, staff_id, email, phone, home_address, password):
        new_staff={
            "name" : staff_name,
            "id" : staff_id,
            "email" : email,
            "phone" : phone,
            "home_address" : home_address,
            "password" : password
        }
        staff.append(new_staff)
        return print(f"{staff_name} added successfully. \n Email: {email}, password: {password}")
    
    # create account for customer
    def createAccountForCustomer(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer=Customer()
                firstname=input("Enter customer firstname: ")
                lastname=input("Enter customer lastname: ")
                email=input("Enter customer email address: ")
                phone=input("Enter customer phone number: ")
                nin=input("Enter customer NIN: ")
                home=input("Enter customer home address: ")
                gender=input("Enter customer gender: ")
                dob=input("Enter customer DOB: ")
                state=input("Enter customer state of origin: ")
                lga=input("Enter customer LGA: ")
                occupation=input("Enter customer Occupation: ")
                account_number=input("Enter 10 digit account number: ")
                customer.resgisterCustomer(account_number, firstname, lastname, email, phone,
                nin, home, gender,dob, state, lga, occupation)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] != staff_user:
                print("Incorrect login credentials")  

    # method to handle staff transfer
    def transfer(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                sender_account=input("Enter sender account number: ")
                receiver_account=input("Enter receiver account number: ")
                customer=Customer()
                customer.transferMoney(sender_account, receiver_account)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Incorrect login credentials")    

    #  preview customer details as a staff
    def previewDetails(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                customer=Customer()
                customer.viewUserDetails(customer_account)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Incorrect login credentials")

    # withdraw money for customer as a staff
    def withdrawal(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                amount=float(input("Enter amount to be withdrawn: "))
                customer=Customer()
                customer.withdrawMoney(customer_account)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Incorrect login credentials")

    # restrict customer account as a staff
    def restrictAccountAccess(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                customer=Customer()
                customer.accountRestriction(customer_account)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Incorrect login credentials")          

                
                            
class Manager:
    # create staff as a manger
    def createStaff(username, password):
        if username==manager["username"] and password==manager["Password"]:
            new_staff=Staff()
            staff_name=input("Enter staff name: ")
            staff_id=input("Enter staff id: ")
            email=input("Enter staff email address: ")
            phone=input("Enter staff phone number: " )
            home_address=input("Enter staff home address: ")
            password=input("create password for staff: ")
            new_staff.addStaff(staff_name, staff_id, email, phone, home_address, password)
        else:
              print("Incorrect login credentials")

    # method for manager to restrict customer account
    def restrictCustomerAccess(username, password):
        if username==manager["username"] and password==manager["Password"]:
            customer=Customer()
            account_number=input("Enter the customer account to be restricted: ")
            customer.accountRestriction(account_number)
        else:
              print("Incorrect login credentials")      

    # methos for manager to delete customer account
    def deleteCustomerAccount(username, password):
        if username==manager["username"] and password==manager["Password"]:
            customer=Customer()
            account_number=input("Enter the customer account to be deleted: ")
            customer.deleteCustomer(account_number)
        else:
              print("Incorrect login credentials")  

    # method for manager to view customer details
    def viewCustomerDetails(username, password):
        if username==manager["username"] and password==manager["Password"]:
            customer=Customer()
            account_number=input("Enter the customer account to be viewed : ")
            customer.viewUserDetails(account_number)
        else:
              print("Incorrect login credentials")   



class mainApp:
    def __init__(self):
        pass


    def appMenu(self):
        print("Welcome to the Memic Bank App")
        print("What do you want to perform?")
        print("1. Create account for a customer as a staff")
        print("2. Deposit money as a staff")
        print("3. Withdraw money as a staff")
        print("4. Transfer money as a customer")
        print("5. Transfer money as a staff")
        print("6. Update customer account details")
        print("7. View customer details as a staff")
        print("8. View customer as a bank manager")
        print("9. Restrict account access as a staff")
        print("10. Restrict access as a manager")
        print("11. Delete customer account as a bank manager")

    def StartApp(self):
        self.appMenu()

        staffObj = Staff()
        customerObj = Customer()
        managerObj = Manager()

        while True:
            choice = input("Enter a number between 1 and 11")
            match choice:
                case "1":
                    staffId = input("Enter your Staff ID: ")
                    staffPassword = input("Enter your login password")
                    staffObj.createAccountForCustomer( staffId, staffPassword)
                case "2":
                    pass
                case "3":
                    staffId = input("Enter your Staff ID: ")
                    staffPassword = input("Enter your login password")
                    staffObj.withdrawal( staffId, staffPassword)
                case "4":
                    sender = input("Enter the sender account number")
                    receiver = input("Enter the receiver account")
                    amount = input("Enter amount to be transfered")   
                    customerObj.transferMoney(sender, receiver, amount)     
                case "5":
                    staffId = input("Enter your Staff ID: ")
                    staffPassword = input("Enter your login password")
                    staffObj.transfer( staffId, staffPassword)
                case "6":
                    print("What do you want to update?")
                    print("1. Email Address")
                    print("2. Phone Number")
                    print("3. Both")
                    updateChoices = ("Enter 1 for email, 2 for phone number, 3 for BOTH")
                    match updateChoices:
                        case "1":
                            email = input("Enter new email")
                            customerObj.updateDetails({"email":email})
                        case "2":
                            phone = input("Enter new phone number: ")
                            customerObj.updateDetails({"phone":phone})
                        case "3":
                            email = input("Enter new email")
                            phone = input("Enter new phone number: ")
                            customerObj.updateDetails({"email":email}, {"phone":phone})
                case "7":
                    staffId = input("Enter your Staff ID: ")
                    staffPassword = input("Enter your login password")
                    staffObj.previewDetails( staffId, staffPassword)
                case "8":
                    username = input("Enter manager username")
                    password = input("Enter manager password")
                    managerObj.viewCustomerDetails(username, password)
                case "9":
                    staffId = input("Enter your staff id")
                    staffPassword = input("Enter your password")
                    staffObj.restrictAccountAccess(staffId, staffPassword)
                case "10":
                    username = input("Enter manager password")
                    password = input("Enter manager password")
                    managerObj.restrictCustomerAccess(username, password)
                case "11":
                    username = input("Enter manager password")
                    password = input("Enter manager password")
                    managerObj.deleteCustomerAccount(username, password)
                case "12":
                    username = input("Enter manager password")
                    password = input("Enter manager password")
                    managerObj.createStaff(username, password)
                case "13":
                    print("Exiting app. Good bye")
                    break
                case "_":
                    print("User input out of range")
#to start app

App = mainApp()

App.StartApp()
                    

                          